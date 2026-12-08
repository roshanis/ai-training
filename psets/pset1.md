# Problem set 1: Set up and the big picture

Do this after [Lecture 1](../lectures/week-1-set-up-and-the-big-picture/README.md). Monday to Friday about 1.5 hours a day, Saturday about 4 hours.

## Day by day

### Monday: Set up the Mac (1.5 hours)

- Check the chip: Apple menu, then About This Mac. "Apple M1" or later is Apple Silicon. "Intel" means an older Mac; one step in week 5 changes for it.
- Open Terminal (Applications, then Utilities). Run `xcode-select --install`. This installs Apple's command line tools, which include Git.
- From the [macOS page on python.org](https://www.python.org/downloads/macos/), install Python 3.12, not the newest version. Some tools used later lag behind the newest Python. When it finishes, open the Python 3.12 folder in Applications and double-click Install Certificates.command. Without this step Python cannot make secure web calls.
- Check it worked: in a new Terminal window, `python3 --version` should print 3.12. On a Mac, always type `python3` and `pip3`, not `python` and `pip`, until week 4 sets up a project folder.
- If a step fails, stop at 1.5 hours and finish on Tuesday.

### Tuesday: Tools and the journal (1.5 hours)

- Install [VS Code](https://code.visualstudio.com/) for Mac.
- Create a GitHub account and work through GitHub's Hello World guide.
- Start the learning journal: one GitHub repository with a README he adds a few lines to each day.

### Wednesday: The big picture (1.5 hours)

- Watch Karpathy's Intro to Large Language Models (about 1 hour).
- While watching, write down every term he could not explain to a friend. He will cross them off over the course.

### Thursday: Try the assistants, first Python (1.5 hours)

- Open free accounts on Claude, ChatGPT and Gemini. Ask all three the same question from his business work and note how the answers differ. Copilot and Grok can wait.
- Python, 45 minutes: chapter 1. Type and run the examples in VS Code.

### Friday: From rules to learning (1.5 hours)

- Read this week's slides on rules versus learning and on training.
- Exercise: in a spreadsheet, list 10 flats with size and price. Guess a line (price = a × size + b), measure the total error, change a and b, and measure again. Do this five times. That loop of guess, measure, adjust is what training is.

### Saturday: Python lab (4 hours)

- Python for Everybody chapters 2 (variables) and 3 (if statements). Type and run every example, and do the exercises at the end of each chapter.
- Finish anything left from the week.
- Journal: one page, in his own words, on "what is a model?"

## Due Saturday

- `python3 --version` prints 3.12 on his Mac.
- A GitHub journal repository with an entry for each day.
- The flats spreadsheet with five rounds of guess, measure, adjust.

## Explain-it checks this week

From the [Explain-it checklist](../explain-it-checklist.md): Machine learning, Training.

Sunday: day off.
