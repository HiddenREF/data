# -*- coding: utf-8 -*-
"""
Created on Thu Nov 19 13:20:06 2026

@author: wk1n25
"""

import pandas as pd

additional_information_file = '../data/REF2021/ref2021_additional_information.csv'

df = pd.read_csv(additional_information_file)
df = df.loc[:, ~df.columns.str.contains('^Unnamed')]
df = df.rename(columns={'uoa_id':'uoa_number', 'output_type': 'output'})
df_statements = df.loc[df['has_additional_information']==True].copy()
df_statements = df_statements[['ref2_id', 'submission_id', 'ukprn', 'institution',
                               'uoa_number', 'uoa', 'output', 'title', 'year',
                               'doi', 'additional_information',]]
df_statements = df_statements.loc[~df_statements.duplicated()]
df_statements['title'] = df_statements['title'].str.strip()

