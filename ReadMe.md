## Building an LLM Application

1. Create Virtual Environment
Syntax: `python -m venv <name>`
`python -m venv venv`

2. Activate the Virtual Environment
Windows: `venv\Scripts\activate`
Mac/linux: `source venv/bin/activate`

3. Install the required libraries (numpy, pandas, openai, langchain, etc)
`pip install -r requirements.txt`

4. Start your Application
`python app.py`


## Versioning the Code using Git & GitHub

1. Check if already in a Git repository
`git status`

2. Initialize a new empty Git Repo
`git init`

3. Move files to Staging Area
`git add <filename>`
OR
`git add .`

4. Commit the changes
`git commit -m "add-commit-msg-here"`

5. List all commits
`git log --all`

6. To Checkout previous commit
`git checkout <commit-id>`

7. To go back to Master branch
`git checkout master`

8. Add a Remote Git Repo
`git remote add origin <remote-repo-url>`

9. Push the changes to Remote Repo
`git push` OR `git push origin master`

10. Pull the changes from the Remote Repo
`git pull` OR `git pull origin master`
