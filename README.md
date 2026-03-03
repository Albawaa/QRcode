## Using the tool

Download the executable from the releases tab and, in a terminal, run:\
`.\QRcode.exe <data_to_encode> <output_path>`

for additionnal parameters run: `.\QRcode.exe -h`


## Setting up the development environment on windows
To set up the development environment to compile on your machine or edit the code:
- make sure you have python installed and that is it callable with `py`
- run the initialization script with: `.\init_dev_venv.ps1`


## Building

To build the executable, run `pyinstaller QRcode.py`.

<br>

### Disclaimer:
The code in this repo is not guaranteed to work, nor be maintained.