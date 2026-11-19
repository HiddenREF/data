# -*- coding: utf-8 -*-
"""
Created on Thu Nov 19 13:20:06 2026

@author: wk1n25
"""

import pandas as pd

additional_information_file = './REF2021/ref2021_additional_information.csv'

df = pd.read_csv(additional_information_file)
# Remove Unnamed index columns
df = df.loc[:, ~df.columns.str.contains('^Unnamed')]
df = df.rename(columns={'uoa_id':'uoa_number', 'output_type': 'output'})

# choose only rows with additional information
df_statements = df.loc[df['has_additional_information']==True].copy()

# remove unnecessary columns
df_statements = df_statements[['ref2_id', 'submission_id', 'ukprn', 'institution',
                               'uoa_number', 'uoa', 'output', 'title', 'doi',
                               'additional_information',]]

# remove duplicated rows
df_statements = df_statements.loc[~df_statements.duplicated(subset=df_statements.columns.difference(['ref2_id', 'submission_id']))]
df_statements['title'] = df_statements['title'].str.strip()


# Join with the main submissions file

submission_file = './REF2021/ref2021_submissions_full.csv'

df_submissions = pd.read_csv(submission_file)
# Remove Unnamed index columns
df_submissions = df_submissions.loc[:, ~df_submissions.columns.str.contains('^Unnamed')]
df_submissions = df_submissions.rename(columns={'unit_of_assessment_number':'uoa_number',
                                                'output_type': 'output', 'institution_ukprn_code': 'ukprn'})


df_submissions = df_submissions.loc[~df_submissions.duplicated(subset=df_submissions.columns.difference(['ID']))]

df_all = pd.merge(df_submissions, df_statements, how='left', on=['title', 'uoa_number', 'uoa',
                                                     'output', 'institution', 'doi', 'ukprn'])

df_small = pd.merge(df_submissions, df_statements, how='right', on=['title', 'uoa_number', 'uoa',
                                                     'output', 'institution', 'doi', 'ukprn'])

######### SAVE CSV WITH ADDITIONAL INFORMATION OF ALL ROWS
# df_all.to_csv('./REF2021/ref2021_additional_information_all.csv')

######### SAVE ONLY ROWS WITH ADDITIONAL INFORMATION
# df_small.to_csv('./REF2021/ref2021_additional_information_small.csv')



# split data by length of 'additional information' - 100 and 300 word statements

# df_100w = df_statements.loc[df_statements['additional_information'].str.split().apply(len)<=100]

# df_300w = df_statements.loc[df_statements['additional_information'].str.split().apply(len)>100]

