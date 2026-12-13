import importlib.util
from pathlib import Path
import subprocess
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts' / 'check_bilingual_skills.py'
SPEC = importlib.util.spec_from_file_location('check_bilingual_skills', SCRIPT)
assert SPEC is not None and SPEC.loader is not None
CHECK = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECK)

DESCRIPTION = 'description: Check the audio and return subtitles. 检查音频并返回字幕。'
BODY = '''# Subtitle skill / 字幕技能

## English

### Workflow

Review the audio and make accurate subtitles.

```md
## Example heading shown inside a code block
```

## 简体中文

### 操作步骤

检查音频并生成准确的字幕。
'''


class CheckBilingualSkillsTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def write(self, relative, text):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')
        return path

    def git(self, *args):
        return subprocess.check_output(['git', '-C', str(self.root), *args])

    def skill(self, relative, description=DESCRIPTION, body=BODY):
        return self.write(relative, f'---\nname: subtitle-skill\n{description}\n---\n\n{body}')

    def test_accepts_bilingual_skill_and_reference(self):
        skill = self.skill('skills/subtitle-skill/SKILL.md')
        self.write('skills/subtitle-skill/references/guide.md', BODY)
        self.assertEqual(list(CHECK.check_skill(skill.parent)), [])

    def test_rejects_monolingual_or_multiline_description(self):
        for description in ('description: Check the audio and return subtitles.',
                            'description: >\n  Check the audio and return subtitles. 检查音频并返回字幕。'):
            with self.subTest(description=description):
                skill = self.skill('skills/subtitle-skill/SKILL.md', description=description)
                self.assertIn('description', CHECK.check_document(skill)[0])

    def test_rejects_fake_translation_hidden_in_code(self):
        doc = self.write('guide.md', BODY.replace('检查音频并生成准确的字幕。', '```bash\n# 检查音频并生成准确的字幕。\n```'))
        self.assertIn('add Simplified Chinese prose', CHECK.check_document(doc)[0])

    def test_rejects_missing_language_in_reference(self):
        doc = self.write('guide.md', BODY.split('## 简体中文', 1)[0])
        self.assertIn('two level-two headings', CHECK.check_document(doc)[0])

    def test_scope_skips_unchanged_archived_and_removed_skills(self):
        self.git('init', '-q')
        for skill in ('legacy', 'changed', 'deleted', 'category/active', '.archive/archived'):
            self.skill(f'skills/{skill}/SKILL.md', body='# Existing monolingual skill\n')
        self.git('add', '.')
        self.git('-c', 'user.email=test@example.invalid', '-c', 'user.name=Test', 'commit', '-qm', 'baseline')
        self.assertEqual(CHECK.changed_skills(self.root, 'HEAD'), [])

        self.write('skills/changed/scripts/do.py', 'print("changed")\n')
        self.write('skills/category/active/references/guide.md', BODY)
        self.write('skills/.archive/archived/notes.md', '# Archive edit\n')
        (self.root / 'skills/deleted/SKILL.md').unlink()
        self.skill('skills/added/SKILL.md')
        self.git('add', 'skills/added')
        expected = ['skills/added', 'skills/category/active', 'skills/changed']
        self.assertEqual([skill.relative_to(self.root).as_posix()
                          for skill in CHECK.changed_skills(self.root, 'HEAD')], expected)

    def test_parent_skill_does_not_check_nested_skill_docs(self):
        parent = self.skill('skills/parent/SKILL.md')
        self.skill('skills/parent/nested/SKILL.md', body='# Existing monolingual skill\n')
        self.assertEqual(list(CHECK.check_skill(parent.parent)), [])


if __name__ == '__main__':
    unittest.main()
