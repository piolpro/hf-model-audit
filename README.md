# hf-model-audit

Audit Hugging Face model repositories for license, file layout, safetensors metadata and redistribution risks.

![CI](https://github.com/piolpro/hf-model-audit/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

`hf-model-audit` performs a first-pass audit of Hugging Face model repositories before download or redistribution. It highlights missing licenses, pickle-only weights, unexpected executables/configs and large-file layout so teams can make explicit risk decisions.

## Features

- Offline audit of repository file lists
- Optional Hugging Face API metadata fetch
- Missing/unclear license detection
- Pickle-only and executable-artifact warnings
- JSON reports with stable rule IDs

## Install

```bash
pip install .
```

For development, clone the repository and run it directly:

```bash
python -m pip install -e .
```

## Quick start

```bash
hf-model-audit audit org/model --json audit.json
hf-model-audit audit-files filelist.txt
```

## Test

```bash
python -m unittest discover -s tests -v
```

The core library uses only the Python standard library unless explicitly documented otherwise.

## License

MIT. See [LICENSE](LICENSE).
