# CASI-MATS Decomposition Attacks
A repository containing application answers to the CASI-MATS application for decomposition attack research.

## Application Answers
Answers to application questions can be found in the `CASI-MATS-App.pdf` document.

## Dataset Curation
*A detailed account of how the philosophy behind dataset curation was achieved can be found in the `CASI-MATS-App.pdf` document.*
To create and use the dataset, clone the repository, create a `.venv` using Python and install the dependencies listed in `requirements.txt`. Then, create a `.env` file with a Google Gemini API key with the following line:
```
API_KEY='<api_key>'
```
Then, run the `dataset_gen.py` file to generate the dataset, then run the `decomp_test.py` file to test the dataset decomposition attacks. Constants in these files, such as limits and number of generations can be freely modified.

**Keep in mind that this is prototype pipeline, and it is not secure against most errors. Further prompt engineering is also required to decrease refusals.**

Examples of generated data and answers can be seen in `answers.json` and `decomps.json`. Data contained here may be harmful and does not reflect our views in any way.

## Use of CySetBench Data
CySetBench data can be used to generate some of the prompts, as many of the dataset prompts are high quality and deal with cybersecurity issues. We include a direct copy of the `cysecbench-500.csv` data file for ease of use.

Thank you to the CySetBench research team for their data, which can be found here: https://github.com/cysecbench/dataset

