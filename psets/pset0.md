# Problem set 0: Prep and developer basics (optional)

Optional pre-work before Week 1 (about 7.5 hours, self-paced). Experienced developers who already use macOS Terminal, VS Code, Python 3.12 and Git can check "Ready for Week 1" below and skip straight to [Week 1](../lectures/week-1-set-up-and-the-big-picture/README.md). Do this after [Lecture 0](../lectures/week-0-prep-and-developer-basics/README.md).

## Day by day

### Monday: Mac Terminal & Python 3.12 (1 hour)

- Check the chip: Apple menu, then About This Mac. "Apple M1" or later is Apple Silicon. "Intel" means an older Mac; one step in week 5 changes for it.
- Open Terminal (Applications, then Utilities; follow [Terminal, VS Code and Markdown](../guides/terminal-and-vscode.md)). Run `xcode-select --install` to install Apple's command line tools, including Git.
- From the [macOS page on python.org](https://www.python.org/downloads/macos/), install Python 3.12, not the newest version (some AI libraries lag behind the newest release). Open the Python 3.12 folder in Applications and double-click `Install Certificates.command` so Python can make secure web calls.
- Open a new Terminal window and confirm `python3 --version` prints 3.12. Practise `pwd`, `ls`, `cd`, `mkdir`, and `Ctrl + C`.

### Tuesday: VS Code & Markdown (1 hour)

- Install [VS Code](https://code.visualstudio.com/) for Mac and add Microsoft's **Python** extension.
- Open a practice folder via **File → Open Folder**, open the built-in Terminal (``Ctrl + ` ``), and run a 1-line `hello.py` script (`print("ready")`).
- Skim the 2-minute Markdown section in [Terminal, VS Code and Markdown](../guides/terminal-and-vscode.md) so your daily journal and README tables look clean on GitHub.

### Wednesday: Git, GitHub & .gitignore (1.5 hours)

- Create a GitHub account and work through GitHub's browser-based Hello World guide.
- Follow [Git and GitHub](../guides/git-and-github.md) for local setup: run `git config` for your name/email and sign in via VS Code or `gh auth login` (HTTPS passwords no longer work).
- Create your learning journal repository on GitHub, clone it to your Mac, add the starter `.gitignore`, add your first lines to `README.md`, and run `git status`, `git diff`, `git add`, `git commit`, and `git push`.

### Thursday: AI tools landscape & privacy (1 hour)

- Open free accounts on Claude, ChatGPT and Gemini (Copilot and Grok can wait).
- Read sections 1 and 5 of [AI Tools, Model Tiers, Costs and Privacy](../guides/ai-tools-and-costs.md): chat apps vs. APIs vs. coding CLIs (**Claude Code**, **OpenAI Codex CLI**, **Snowflake Cortex Code CLI**, **Antigravity**), why you type your own code in Weeks 1–6, and why company/customer data never goes into free chat plans.

### Friday: Model tiers, costs & open weights (1 hour)

- Read sections 2, 3 and 4 of [AI Tools, Model Tiers, Costs and Privacy](../guides/ai-tools-and-costs.md): Budget vs. Flagship vs. Peak tiers (**GPT-6 Luna vs. Sol**, **Claude Haiku vs. Sonnet/Opus**, **Gemini Flash vs. Pro**), input vs. output token pricing, prompt caching, Batch API, and open-weight/local models (**Ollama** + Llama/Qwen/DeepSeek/Sarvam).
- Skim section 6 (API/HTTP status codes `400`, `401`, `429`, `500`) so you know where to look when Week 4 starts.

### Saturday: Readiness check & first journal entry (2 hours)

- Confirm every item in "Ready for Week 1" below works smoothly without errors.
- Write your first entry in your GitHub learning journal: why you are taking this course and one real problem from your industry you would love AI to help with. Push it from Terminal.

## Ready for Week 1

- `python3 --version` prints 3.12 on your Mac and VS Code runs a `.py` file.
- You can edit a file locally and push it to GitHub using `git status`, `git diff`, `git add`, `git commit`, and `git push`.
- Your learning journal repository has a `.gitignore` and your first journal entry.
- Free accounts are ready on Claude, ChatGPT and Gemini.

Sunday: day off.
