# LLM Development Log

| # | Date | LLM and Version | Goal | Result | What I Checked, Fixed or Changed |
|---|---|---|---|---|---|
| 1 | 12/06/2026 | ChatGPT (GPT-6.2) | Set up the Python development environment in VS Code. | Encountered a PowerShell execution policy error when activating the virtual environment. | Adjusted the execution policy for the current session and installed the required dependencies. |
| 2 | 12/06/2026 | ChatGPT (GPT-6.2) | Develop the dashboard structure and KPI calculations. | Created the initial dashboard layout and calculated the key performance indicators. | Reviewed the calculations for revenue, profit, profit margin, orders, and return rate. |
| 3 | 12/07/2026 | ChatGPT (GPT-6.2) | Develop visualizations using Streamlit and Plotly. | Created visualizations to address the project goals. | Adjusted chart labels, colors, formatting, and layout to improve readability. |
| 4 | 12/08/2026 | ChatGPT (GPT-6.2) | Resolve issues with the geographic visualization. | Encountered code indentation and map sizing issues. | Corrected the code structure and adjusted the map dimensions to fit the dashboard layout. |
| 5 | 12/09/2026 | ChatGPT (GPT-6.2) | Configure the GitHub repository and project dependencies. | Established the repository structure and application setup instructions. | Reviewed the requirements.txt, README.md, and .gitignore files. |
| 6 | 12/16/2026 | ChatGPT (GPT-6.2) | Improve the filtering functionality across dashboard components. | Identified inconsistencies in how filters affected different visualizations. | Updated the filtering logic and used a left join to retain transactions with unmatched customer records. |
| 7 | 12/16/2026 | ChatGPT (GPT-6.2) | Improve the customer scatterplot. | It was difficult to identify how filter selections affected the customer population. | Added a dynamic customer counter and clarified that the visualization represents lifetime spending. |
| 8 | 12/16/2026 | ChatGPT (GPT-6.2) | Improve dashboard usability and handle empty filter selections. | Implemented a warning message and reset functionality. | Tested empty selections and verified that resetting the filters restored the default dashboard results. |
| 9 | 12/16/2026 | ChatGPT (GPT-6.2) | Validate the accuracy of the dashboard calculations. | Identified a small difference between the initial Excel and dashboard revenue totals. | Reviewed the Excel calculations and confirmed that revenue, profit, and profit margin matched after rounding. |
| 10 | 12/16/2026 | ChatGPT (GPT-6.2) | Update the application in the GitHub repository. | The local project directory was not recognized as a Git repository. | Identified the directory issue and updated the application directly through GitHub. |

