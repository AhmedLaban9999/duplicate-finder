# Duplicate Customers Finder for ArcGIS Pro

**Version 1.0.0**

Duplicate Customers Finder is an ArcGIS Pro geoprocessing tool that finds customers who exist in your system under **more than one code**: the same shop, with the same or a similar name, at the same place or within a few metres.

It reads a customers sheet (Excel or CSV) and produces three outputs:

- An analysis workbook with every duplicate case, the codes to close, summaries per branch and per sector, and codes that share exactly the same point.
- One simple decision file per branch. The sales team picks a decision for every code from a dropdown: keep it, close it, or "not a duplicate".
- Map layers in ArcGIS Pro, with one group layer per branch. Duplicate codes are coloured by confidence, with a line from every extra code to the code that should stay.

Outputs can be in **Arabic or English**.

---

## Contents

1. [What you need](#1-what-you-need)
2. [Installation](#2-installation)
3. [Preparing the customers sheet](#3-preparing-the-customers-sheet)
4. [Running the tool](#4-running-the-tool)
5. [Tool parameters](#5-tool-parameters)
6. [Outputs](#6-outputs)
7. [The branch decision files](#7-the-branch-decision-files)
8. [How duplicates are found](#8-how-duplicates-are-found)
9. [How it works inside](#9-how-it-works-inside)
10. [Run log and version](#10-run-log-and-version)
11. [Troubleshooting](#11-troubleshooting)
12. [Privacy and security](#12-privacy-and-security)
13. [Credits](#13-credits)

---

## 1. What you need

| Requirement | Notes |
|---|---|
| Windows 10 / 11 | |
| **ArcGIS Pro 3.x** | Tested on ArcGIS Pro 3.6. It must be licensed and signed in as usual. |
| Microsoft Excel (or any program that opens `.xlsx`) | To read the outputs and fill in the decision files. Not needed to run the tool. |

Nothing else is installed. The tool uses only the Python packages that come with ArcGIS Pro.

---

## 2. Installation

1. Download the tool from <https://github.com/AhmedLaban9999/duplicate-finder>:
   1. Click **Code > Download ZIP**.
   2. Extract it to a permanent location on your PC, for example `D:\Tools\Duplicate Finder`.
   - Keep all the files together.
   - Avoid moving the folder after installation. If you do move it, run `Install.bat` again.
2. Double-click **`Install.bat`**. It creates the ArcGIS Pro project **`Duplicate Finder.aprx`** in the same folder, with the toolbox, a map named *Duplicate Customers* and a default geodatabase.
3. Open **`Duplicate Finder.aprx`** in ArcGIS Pro.
4. In the **Catalog** pane, expand **Toolboxes > DuplicateFinder.pyt** and open **Find Duplicate Customers**.

You can also add `DuplicateFinder.pyt` to any other project: in the Catalog pane, right-click **Toolboxes > Add Toolbox**.

### Allowing the toolbox to run (first time only)

ArcGIS Pro asks you to confirm before it runs Python toolboxes.

- If a message asks whether to trust or allow the toolbox code, choose **Yes**.
- If the toolbox shows a red **!** mark, or it does not open:
  1. In the Catalog pane, right-click **DuplicateFinder.pyt**.
  2. Choose **Refresh Python Toolbox Access Permission** (or the similar permission option in your Pro version).
  3. Allow it.

> The toolbox is encrypted. You can run it, but its code cannot be opened or edited.

---

## 3. Preparing the customers sheet

The input is one Excel file (`.xlsx`, `.xlsm`, `.xls`) or CSV file. Each row is one customer, or one customer on one route: a customer code that appears on several rows is treated as **one** customer.

You can use the sheet in one of two ways, chosen with the **Columns** parameter.

### 3.1 Company default columns (Visit Plan sheet)

Choose **Company default columns (Visit Plan sheet)** when your file is a Visit Plan export with these column names:

| Column | Required | Used as |
|---|---|---|
| `Customer SAP Code` | **Yes** | Customer code |
| `Customer Name` | **Yes** | Customer name |
| `LATITUDE` | **Yes** | Latitude, decimal degrees |
| `LONGITUDE` | **Yes** | Longitude, decimal degrees |
| `Sales Office` | No | Branch: one decision file and one map group per branch |
| `Route ID` | No | Route |
| `Customer Group 1` (or `Customer Group`) | No | Sector / channel |
| `ADDRESS` | No | Address, shown in the outputs |

The visit-day columns (`Saturday` … `Friday`, `Every Week`) are read automatically when they exist. They are shown in the *Sectors and Routes* sheet; you never have to pick them.

### 3.2 Choose the columns myself

Choose **Choose the columns myself** for any other file. A list of your file's column names appears for each field, and the tool pre-selects the column it thinks fits (for example `Shop Name` for the customer name, or `Lng` for the longitude). Check every choice.

| Field | Required | Description |
|---|---|---|
| **Customer Code Column** | **Yes** | The code you would close or keep. |
| **Customer Name Column** | **Yes** | Shop / customer name, Arabic or English. |
| **Latitude Column** | **Yes** | Decimal degrees, for example `30.0444`. |
| **Longitude Column** | **Yes** | Decimal degrees, for example `31.2357`. |
| **Branch Column** | No | Without it, all customers are one branch named `All`. |
| **Route Column** | No | Used in the score (same route = stronger) and to choose the code to keep. |
| **Sector / Channel Column** | No | Shown in the outputs and summaries. |
| **Address Column** | No | Shown in the outputs. |

### Rules the tool applies to the input

- **Customers without a usable location** (empty, not a number, or zero) cannot be matched by distance. They are listed in the **No Location** sheet, together with any customer in the same branch that has exactly the same name.
- **Placeholder accounts** such as "new customer" or "gifts & samples" are ignored. The list of words is a parameter (see [section 5](#5-tool-parameters)).
- **The same code on several routes or sectors is one customer.** It is never reported as a duplicate of itself; its routes and sectors are listed together.

---

## 4. Running the tool

1. Open **Find Duplicate Customers**.
2. **Customers File:** choose your Excel or CSV file. For Excel, pick the **Sheet Name**; the first sheet is selected by default.
3. **Columns:** keep the company default, or choose your own columns (see [section 3](#3-preparing-the-customers-sheet)).
4. **Output Language:** `العربية` (default) or `English`. It sets the language of the sheets, the decision dropdowns and the map layer names.
5. Check the **Output Folder**. By default it is the input file's folder.
6. Optional: open **Advanced** to change the search distance, the name similarity, and the words to ignore.
7. Click **Run**.

Progress and results appear in the tool's messages. When the tool is run from ArcGIS Pro with **Add map layers** ticked, the layers are added to the active map.

About 75,000 customer codes take 3 to 4 minutes. A few thousand take a few seconds.

---

## 5. Tool parameters

| Parameter | Required | Description |
|---|---|---|
| **Customers File (Excel / CSV)** | Yes | The customers sheet. |
| **Sheet Name** | No | The worksheet to read. Leave empty to use the first sheet. |
| **Columns** | Yes | *Company default columns (Visit Plan sheet)* or *Choose the columns myself*. |
| **Customer Code / Name / Latitude / Longitude Column** | Yes | Filled automatically in default mode. |
| **Branch / Route / Sector / Address Column** | No | Optional columns. See [section 3.2](#32-choose-the-columns-myself). |
| **Output Language** | Yes | `العربية` or `English`. |
| **Output Folder** | Yes | A folder named `Duplicate_Customers` is created inside it. |
| **Create one decision file per branch** | No | Default: on. |
| **Add map layers** | No | Default: on. Writes the geodatabase and adds the layers to the active map. |
| **Search Distance (meters)** *(Advanced)* | No | Default `200`. Two codes farther apart than this are never compared. Allowed 1 to 5,000. |
| **Lowest Name Similarity (%)** *(Advanced)* | No | Default `75`. Pairs with a lower name similarity are ignored. Allowed 30 to 100. |
| **Ignore customers whose name contains** *(Advanced)* | No | Placeholder accounts. Default: `عميل جديد`, `هدايا و عينات`, `عينات`. |
| **Extra words to ignore in names** *(Advanced)* | No | Shop-type words to remove before comparing names, in addition to the built-in list (for example `ماركت`, `سوبر ماركت`, `بقالة`, `market`, `kiosk`). |
| **A name is 'common' when this many codes use it** *(Advanced)* | No | Default `30`. Very common names (for example `الحمد`) need to be closer to count as a duplicate. |

---

## 6. Outputs

```
<Output Folder>\
│  DuplicateFinder_Log.csv                    run log (one line per run)
└─ Duplicate_Customers\
   │  Duplicate_Customers_Analysis.xlsx       full analysis
   ├─ Branch_Files\
   │     Duplicates_<branch>.xlsx             one decision file per branch
   └─ Duplicates.gdb                          map layers
```

Running again into the same Output Folder replaces these files. If a file is open in Excel it cannot be replaced; the tool warns and skips it. Close it and run again.

### 6.1 Analysis workbook – `Duplicate_Customers_Analysis.xlsx`

Sheet names below are the English ones; with Arabic output they are in Arabic.

| Sheet | Content |
|---|---|
| **Summary** | Totals: customers read, codes with and without location, cases and codes per similarity level, codes that could be closed, same-point groups, and the settings used. |
| **By Branch** | Per branch: cases, codes and codes to close, per level. |
| **By Sector** | Per sector: duplicate codes and codes to close. Only when a sector column exists. |
| **Cases (one row each)** | One row per case: the code to keep and up to the first duplicates side by side, with distance and name similarity. |
| **Codes to Close** | The suggested list of codes to close, each with the code that stays. |
| **Cases (detailed)** | One row per code in every case, with sectors, routes, distance to the kept code and a Google Maps link. |
| **Pair Details** | Every matched pair with its score and the reasons (same route, common name, branch number, …). |
| **Sectors and Routes** | For each duplicate code: every sector / route / visit days it appears on. |
| **Sector Matrix** | Which sector pairs share duplicate customers. Only when a sector column exists. |
| **Same Point** | Codes that sit on exactly the same coordinates (less than 1 m apart), even with different names. Usually a data-entry problem worth checking. |
| **No Location** | Codes without a usable location, and same-name codes in the same branch. |
| **How It Works** | A short explanation of the method and the levels. |

### 6.2 Map layers

The layers are saved in `Duplicates.gdb`:

| Feature class | Geometry | Content |
|---|---|---|
| `Duplicate_Customers` | Point | Every code in a case: branch, case number, level, role (keep / close), code, name, sectors, routes, kept code, distance, similarity, Google Maps link. |
| `Duplicate_Links` | Line | A line from each extra code to the code that stays. |
| `Same_Point_Codes` | Point | Codes that share exactly the same point. |

In the map, the tool adds a group layer **Duplicate Customers**:

```
Duplicate Customers
├─ <Branch A> (number of cases)
│   ├─ <Branch A> - links
│   └─ <Branch A> - codes
├─ <Branch B> (…)
│   …
└─ Same Point              (hidden by default)
```

- Colours: **High** red, **Medium** orange, **Low** blue.
- The code to keep is a large point with a black outline; codes to close are small points.
- Turn branches on and off from the Contents pane. Labels with the case number are prepared but off; turn them on from the layer's Labeling tab.

---

## 7. The branch decision files

Each `Duplicates_<branch>.xlsx` is a simple file for the branch team:

- **Read Me First:** what to do, and live progress counters (how many cases are done, and how many still need a decision).
- **Cases:** every code of every case, grouped by case number (1, 2, 3, … in each file), with name, Google Maps link, distance from the first code, and the tool's suggestion.

For each code, the team picks a **Decision** from the dropdown:

| Decision (English) | Decision (Arabic) | Meaning |
|---|---|---|
| Keep active | يفضل شغال | This code stays. |
| Close | يتقفل | This code is closed; the shop continues on the code that stays. |
| Not a duplicate (different shop) | مش مكرر (محل مختلف) | Different shops; nothing is closed. |

The **Case status** column checks each case: *Missing* (a decision is empty), *Error: no code kept* (codes were closed but none was kept), *Done – with closing*, or *Done – nothing closed*.

The sheets are not protected: teams can sort, filter and add notes. Keep the *Case No.* column so cases stay together.

---

## 8. How duplicates are found

1. **Clean the names.** Arabic letter forms are unified (`أ إ آ → ا`, `ة → ه`, `ى → ي`), diacritics and punctuation are removed, and shop-type words (`ماركت`, `سوبر ماركت`, `بقالة`, `market`, …) are dropped. `ماركت النعناعي` and `اسواق النعناعى` both become `النعناعي`.
2. **Find neighbours.** For every code with a location, all other codes within the search distance are found. Distances are exact (haversine).
3. **Compare names.** Name similarity is a word-order-independent match from 0 to 100. A name fully contained in the other (`الصديق` in `الصديق للتجارة`) counts as a strong match.
4. **Score each pair** from the similarity and the distance, then adjust it:

   | Rule | Effect |
   |---|---|
   | Same branch | stronger; different branches weaker |
   | Same route, or different sectors | stronger (often the same shop opened twice by two teams) |
   | Very common name (for example `الحمد`) | weaker, much weaker beyond 20 m |
   | Different branch numbers (`السلام 2` vs `السلام 3`) | much weaker: usually two branches of a chain |
   | Very short or one-word names that differ by a letter | weaker |

5. **Levels.**

   | Level | Score | Extra condition |
   |---|---|---|
   | **High** | 80 and above | Name similarity ≥ 90 within 60 m, or one name contained in the other within 30 m. Never for common names beyond 10 m or different branch numbers. |
   | **Medium** | 65 – 79 | |
   | **Low** | 50 – 64 | |

6. **Build cases.** Pairs are joined into cases level by level, so weak matches never chain two different shops into one case. A case's level is its strongest pair.
7. **Choose the code to keep.** The code on the most routes; if equal, the lowest code. This is only a suggestion; the branch team decides in the decision file.

> **High** cases are almost always real duplicates. **Medium** need a quick look. **Low** need a field check.

---

## 9. How it works inside

### 9.1 Workflow

```mermaid
flowchart TD
    A[Customers sheet<br/>Excel / CSV] --> B[Read columns<br/>company default or user-chosen]
    B --> C[One record per customer code<br/>routes, sectors, visit days]
    C --> D[Clean names<br/>Arabic forms, shop-type words]
    D --> E[Neighbours within the search distance<br/>KD-tree + haversine]
    E --> F[Score pairs<br/>name similarity, distance, rules]
    F --> G[Cases level by level<br/>and the code to keep]
    G --> H[Analysis workbook]
    G --> I[Branch decision files]
    G --> J[File geodatabase<br/>points, links, same point]
    J --> K[Group layer per branch<br/>in the active map]
    H --> L[Run log CSV]
```

### 9.2 Technology

| Layer | Technology |
|---|---|
| Platform | **ArcGIS Pro 3.x** Python toolbox (`.pyt`), **ArcPy** for the geodatabase, feature classes, group layers and symbology |
| Language | **Python 3** (ArcGIS Pro's `arcgispro-py3` environment). No extra packages. |
| Data processing | **pandas**, **NumPy** |
| Spatial search | **SciPy** `cKDTree` on projected metres, then exact haversine distance |
| Name matching | Python `difflib` with word-sorted comparison and Arabic normalisation |
| Excel | **openpyxl**: dropdowns (data validation), conditional formatting, status formulas |
| Security | Encrypted Python toolbox (ArcPy `EncryptPYT`) |

---

## 10. Run log and version

- The tool version is shown at the start of every run, in the Summary sheet, and in `VERSION.txt`.
- Every run adds one line to **`DuplicateFinder_Log.csv`** in the Output Folder: date and time, Windows user, version, input file, column mode, language, search distance and similarity, and the counts (codes, codes without location, cases per level, codes in cases, codes to close, same-point codes).

---

## 11. Troubleshooting

| Problem | Solution |
|---|---|
| The toolbox shows a red **!** or does not open | Right-click **DuplicateFinder.pyt > Refresh Python Toolbox Access Permission** and allow it. |
| *This sheet is not in the default format (missing: …)* | Your file is not a Visit Plan export, or the Sheet Name is wrong. Choose **Choose the columns myself**. |
| The column lists are empty | Choose the Customers File (and Sheet Name) first; the lists are filled from the file. |
| *Output Folder does not exist* | Choose an existing folder. |
| *… is open in Excel and was not replaced* | Close the file in Excel and run again. |
| Very few duplicates | Check the coordinates are in decimal degrees and Latitude / Longitude are not swapped. Try a larger search distance. |
| Too many Low cases | Raise **Lowest Name Similarity** to 80 or 85, or work only on High and Medium. |
| A chain's branches (`X 1`, `X 2`) appear as duplicates | They are scored much lower and never High; mark them *Not a duplicate*. |
| No layers in the map | Run the tool from inside ArcGIS Pro with **Add map layers** ticked and a map open. The layers are always saved in `Duplicates.gdb`, so you can also add them by hand. |

---

## 12. Privacy and security

- The tool runs entirely on your PC and needs no internet connection.
- Customer data is read from your file and written only to your Output Folder. Nothing is uploaded anywhere.
- The Google Maps links in the outputs are plain links; nothing is sent until someone clicks one.

---

## 13. Credits

Developed by **Ahmed Laban**, GIS Developer · 01129332652

Duplicate Customers Finder v1.0.0. The tool is distributed for use only; its code is encrypted and may not be modified or redistributed without permission.
