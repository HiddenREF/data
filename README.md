# Data used in HiddenREF analyses

This repository contains data used in work undertaken by Hidden REF. It includes files obtained directly from [REF 2021 website](https://2021.ref.ac.uk) and through the REF 2021 API, as well as derived datasets created by reorganising, combining, and processing these sources to support further analysis.

## Licence

The data in this repository are licensed under the
[Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE) licence.

Files [REF2021-results.xlsx](https://github.com/HiddenREF/data/blob/main/REF2021/REF2021-results.xlsx) and [REF2021-submissions.xlsx](https://github.com/HiddenREF/data/blob/main/REF2021/REF2021-submissions.xlsx) have been directly copied from [REF2021 website](https://2021.ref.ac.uk).
Original licence: [CC BY 4.0](LICENSE).

'Additional Information' (e.g. statements explaining the research process for not-traditionally submitted outputs, or justifying double-weighting for long-form outputs, see [REF 2021 Guidance on Submissions](https://2021.ref.ac.uk/media/1447/ref-2019_01-guidance-on-submissions.pdf) for more information) has been obtained from the [REF 2021 website](https://2021.ref.ac.uk) via API, carrying original licence: [CC BY 4.0](LICENSE).

The original data have been reorganised and processed for this
repository. Changes include reformatting into a .csv file, and merging the 'Additional Information' field with other metadata.

See the [LICENSE](LICENSE) file for details.

### Files

- `translate_to_csv.py` - translates a specified sheet from a supplied .xlsx file into a .csv file, ignoring the descriptive headings
- `clean_additional_information.py` - merges the 'additional information' collected with the submissions' metadata
- `REF2021/` - contains both original REF2021 metadata files and the transformed .csv files

Included Python scripts require `pandas` and `re` modules to run.
