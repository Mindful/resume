# Resume
This repository holds my personal resume, and a simple script to build variations of it in multiple lengths/languages. 

## Building PDFs

Run `python3 make.py` to build the English and Japanese versions in `pdfs/`.
The `nopii` versions include the public contact block. To also build `pii`
versions with a phone number, create a local `pii.tex` with this command:
```latex
\newcommand{\phonenumber}{xxx-yyy-zzzz}
```

## Requirements
Noto sans
```shell
# linux
apt install fonts-noto latex-cjk-al texlive-fonts-extra

# mac
brew tap homebrew/cask-fonts 
brew install font-noto-sans
brew install font-noto-sans-cjk
```




