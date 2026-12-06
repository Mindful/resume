from itertools import product
from pathlib import Path
from shutil import copyfile
from subprocess import run
from tempfile import TemporaryDirectory


def main():
    root = Path(__file__).resolve().parent
    pdfs = root / 'pdfs'
    pdfs.mkdir(exist_ok=True)
    contact_variants = ('nopii', 'pii') if (root / 'pii.tex').is_file() else ('nopii',)

    with TemporaryDirectory(prefix='resume-build-') as build:
        for name, contact, language in product(
            ('resume', 'interpreter_resume'), contact_variants, ('nouseja', 'useja')
        ):
            toggles = ''.join(
                rf'\toggletrue{{{toggle}}}'
                for toggle in (contact, language)
                if toggle in ('pii', 'useja')
            )
            source = rf'\AtBeginDocument{{{toggles}}}\input{{{name}.tex}}'
            target = pdfs / f'{name}-{contact}-{language}.pdf'
            print(target.relative_to(root), flush=True)
            run(
                ['xelatex', '-interaction=nonstopmode', '-halt-on-error',
                 f'-jobname={name}', f'-output-directory={build}', source],
                cwd=root,
                check=True,
            )
            copyfile(Path(build) / f'{name}.pdf', target)


if __name__ == '__main__':
    main()
