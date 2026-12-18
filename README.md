# VR Event Data Analysis (November 2026)

## Set Up

### 1. Install Python and R
- Python 3.13 (analysis run with 3.13.5)
- R 4.6.1

Install R before setting up Python; the `rpy2` package requires an existing R installation.

### 2. Clone this repository
```bash
git clone https://github.com/NC4Lab/kim2026movement_analysis_eventdata.git
cd kim2026movement_analysis_eventdata
```

### 3. Set up Python
```bash
python3.13 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 4. Set up R
Start R from this folder (e.g., run `R` in a terminal here, or open the folder in RStudio). renv bootstraps itself on first launch. Then run:
```r
renv::restore()
```

### 5. Data
The data are deposited on Borealis, the Canadian Dataverse Repository:
https://doi.org/10.5683/SP4/UPKMRQ

1. Download the dataset in its **original file format**. Borealis also makes
   tab-delimited (`.tab`) copies of spreadsheets and CSV files; those will not
   work, because the notebook reads `VR_Participant_Data.xlsx` and the two `.csv`
   files by name.
2. Create a `data/` folder at the top level of this repository and copy the
   contents of the downloaded dataset into it, so that it looks like this:
   ```
   data/
     vr_task_data/                 EventData_*.json session logs
     VR_Participant_Data.xlsx
     sun_users.csv
     manual_misclick_trials.csv
   ```
   `vr_task_data/` in the deposit also holds the `ContinuousData_*.bin` files
   (about 1.5 GB). This notebook does not read them, so you can leave them out;
   they are used by
   [kim2026movement_analysis_continuousdata](https://github.com/NC4Lab/kim2026movement_analysis_continuousdata).

`data/` is listed in `.gitignore`, so the data are never committed.

### 6. Run the notebook
From this folder, with `.venv` activated, launch `jupyter lab` or `jupyter notebook` and open `vr_analysis.ipynb`.
Select the **Python 3 (ipykernel)** kernel (in VS Code, select the `.venv` interpreter).

Run the cells under "0. Environment Check" first. All set if it prints "ALL PRESENT" for both Python and R packages.
Then run the remaining cells in order from top to bottom.

## Outputs
- `outputs/tables/`: all manuscript and supplementary tables (`.csv` and `.docx`)
- `outputs/FigureS1_AgeDistribution.png`: Supplementary Figure 1
- `outputs/all_trial_data.csv`: trial-level analysis dataset, generated when the notebook is run (not included in this repository)
