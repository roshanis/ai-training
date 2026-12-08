# Slides source

The lecture slides are built from `course.py` (the course content) by `build_decks.js`.

1. Export the content: `python3 -c "import course, json; json.dump([{k: w.get(k) for k in ['n','title','summary','objectives','ideas','days','deliverable','checks','office']} for w in course.WEEKS], open('weeks.json','w'), ensure_ascii=False)"`
2. `npm install`
3. `node build_decks.js <output folder>` writes one PowerPoint file per week.
4. Export each file to PDF, for example with LibreOffice: `soffice --headless --convert-to pdf *.pptx`.

The slides use the Inter font.
