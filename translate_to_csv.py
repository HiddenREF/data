# -*- coding: utf-8 -*-
"""
Created on Fri Jan 30 10:42:34 2026

@author: wkije

Initially LLM-generated code for translating the REF2021 submissions spreadsheet
to csv for further analysis and scraping.
"""

import pandas as pd
import re

def xlsx_to_csv(file_name, sheet_name = 'Sheet1', shorten = False, column_row = 1):
    # ---------------------------------------------------------
    # 1. Load the REF submissions spreadsheet
    # ---------------------------------------------------------
    # Replace with your actual file path
    
    
    df = pd.read_excel(f"{file_name}.xlsx", sheet_name=sheet_name, header=0)
    
    # ---------------------------------------------------------
    # 2. Standardise column names
    # ---------------------------------------------------------
    if column_row>1:
        df.columns = df.iloc[column_row-1]
        df = df.drop(df.index[:column_row])
    df.columns = (
        df.columns
        .str.strip()
        .str.replace(r"\s+", "_", regex=True)
        .str.replace(r"[^A-Za-z0-9_]", "", regex=True)
        .str.lower()
    )
    
    # ---------------------------------------------------------
    # 3. Extract identifiers (DOI, ISBN, ISSN) from text fields
    # ---------------------------------------------------------
    def extract_doi(text):
        if not isinstance(text, str):
            return None
        m = re.search(r"10\.\d{4,9}/[-._;()/:A-Za-z0-9]+", text)
        return m.group(0) if m else None
    
    def extract_isbn(text):
        if not isinstance(text, str):
            return None
        m = re.search(r"\b97[89][-0-9A-Za-z]{10,}\b", text)
        return m.group(0) if m else None
    
    def extract_issn(text):
        if not isinstance(text, str):
            return None
        m = re.search(r"\b\d{4}-\d{3}[\dxX]\b", text)
        return m.group(0) if m else None
    
    # REF spreadsheets usually store identifiers in "output_details" or similar
    text_cols = ["output_details", "publication_details", "output_title"]
    
    for col in text_cols:
        if col in df.columns:
            df["doi"] = df.get("doi", None) or df[col].apply(extract_doi)
            df["isbn"] = df.get("isbn", None) or df[col].apply(extract_isbn)
            df["issn"] = df.get("issn", None) or df[col].apply(extract_issn)
    
    # ---------------------------------------------------------
    # 4. Clean institution, UOA, and output fields
    # ---------------------------------------------------------
    rename_map = {
        "institution_name": "institution",
        "multiplesubmission": "multiple_submission_letter",
        "unit_of_assessment_name": "uoa",
        "unitofassessment": 'uoa',
        "output_title": "title",
        "outputtype": "output_type",
        "volumetitle": "volume_title",
        "articlenumber": "article_number",
        "patentnumber": "patent_number",
        'numberofadditionalauthors': 'number_of_additional_authors',
        "isnonenglishoutput": "nonenglish",
        "proposedoubleweighing": "propose_double_weighing",
        "isreserveoutput": "is_reserve_output",
        "englishabstract": "abstract",
        "researchgroup": "research_group",
        "citedbycount": "citation_count",
        "crossrefertouoa": "crossreferral_requested",
        "additionalinformation": "suplementary_information",
        '4': '4_stars',
        '3': '3_stars',
        '2': '2_stars',
        '1': '1_stars',
        '_of_eligible_staff_submitted':'percent_of_eligible_staff_submitted'
    }
    
    df = df.rename(columns={k: v for k, v in rename_map.items() if k in df.columns})
    
    # Drop empty rows
    if 'title' in df.columns:
        df = df.dropna(subset=["title"], how="all")
    if 'ID' not in list(df.keys()):
        df['ID'] = [str(i) for i in range(len(df))]
    
    df = df.loc[:, ~df.columns.str.contains('^Unnamed')] # Removing the 'Unnamed' columns
    
    if shorten:
        # ---------------------------------------------------------
        # 5. Keep only the columns needed for the abstract pipeline
        # ---------------------------------------------------------
        keep_cols = [
            "institution",
            "uoa",
            "title",
            "doi",
            "isbn",
            "issn",
            "output_type"
        ]
        
        existing_cols = [c for c in keep_cols if c in df.columns]
        clean_df = df[existing_cols].copy()
        
        # ---------------------------------------------------------
        # 6. Save to CSV
        # ---------------------------------------------------------
        clean_df.to_csv(f"{file_name}_short.csv", index=False)
    
    df.to_csv(f"{file_name}.csv")    
    
    print(f"Clean CSV created: {file_name}.csv")
    print(df.head())
    return 0
    
if __name__ == "__main__":
    #file_name = 'REF2021-submissions'
    #xlsx_to_csv(file_name, sheet_name='Outputs', column_row=4)
    file_name = './REF2021/REF2021-ImpactCaseStudies'
    xlsx_to_csv(file_name, sheet_name='Sheet1', column_row=1)

    #file_name = 'REF2014_Other'
    #xlsx_to_csv(file_name, shorten=True)
    #file_name = 'REF2021-results'
    #xlsx_to_csv(file_name, column_row = 6)