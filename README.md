# Azure Flask Application Deployment Assignment

## Project Overview
This project demonstrates the deployment of a Flask application on a Virtual Machine in Microsoft Azure. The application connects to Azure Blob Storage using the Azure SDK and lists files available inside a specified folder within a blob container.

# Storage Setup

A storage account was created in the East US region.

Inside the storage account:

- Folders created:
  - folder1
  - folder2
  - folder3

## Uploaded Files

```text
folder1/doc1.txt
folder2/doc2.txt
folder3/doc3.txt
```

---
# Flask Application

The Flask application accepts a folder name as input and returns the list of files available in the corresponding folder.

## Flask API Endpoint

```text
GET /list-files?folder=<folder_name>

http:// 20.221.72.144:5000/list-files?folder=folder1
```

# VM Deployment

The Flask application was deployed on an Ubuntu Virtual Machine.

## Steps Performed

### 1. Connected to VM using SSH

```bash
ssh spmvirtualmachine@20.221.72.144
```

### 2. Created Python Virtual Environment

```bash
python3 -m venv appenv
source appenv/bin/activate
```

### 3. Installed Dependencies

```bash
pip install flask azure-storage-blob
```

### 4. Started Flask Application

```bash
python3 app.py
```

---

# Billing Information

## Screenshot

![Cost analysis Screenshot](images/costanalysis_charts.png)

![Billing Info Screenshot](images/Billing%20Screenshot.png)
PR update
