// Builds one editable PowerPoint (.pptx) lecture deck per week from weeks.json.
// First run `python3 slides-source/build_course.py --no-pdf` to generate weeks.json.
const fs = require("fs");
const path = require("path");
const pptxgen = require("pptxgenjs");

const THEME = {
  name: "AI 101: AI from First Principles",
  headFontFace: "Inter",
  bodyFontFace: "Inter",
  colors: {
    navy: "1B2A41",
    white: "FFFFFF",
    surface: "F4F6F8",
    amber: "E8891C",
    amberDark: "B8650A",
    teal: "2A9D8F",
    slate: "5C6B7A",
    cream: "F6D7B0",
    officeBg: "FFF6EB",
    mint: "D7E9E6",
    darkBody: "D8E0E8",
  },
};

const OUT = process.argv[2] || path.join(__dirname, "dist");
const weeksPath = path.join(__dirname, "weeks.json");
if (!fs.existsSync(weeksPath)) {
  console.error("Missing weeks.json. Run `python3 slides-source/build_course.py --no-pdf` first.");
  process.exit(1);
}
const weeks = JSON.parse(fs.readFileSync(weeksPath, "utf8"));
const DEFAULT_HOURS = {
  Monday: "1.5 h",
  Tuesday: "1.5 h",
  Wednesday: "1.5 h",
  Thursday: "1.5 h",
  Friday: "1.5 h",
  Saturday: "4 h",
};

function dayHour(w, day) {
  if (w.day_hours && w.day_hours[day]) return w.day_hours[day][1];
  return DEFAULT_HOURS[day] || "";
}

function fileName(w) {
  return w.pdf ? w.pdf.replace(/\.pdf$/i, ".pptx") : `Week${w.n}_${w.title.replace(/,/g, "").replace(/ /g, "_")}.pptx`;
}

const plain = (s) =>
  s
    .replace(/\[([^\]]+)\]\([^)]+\)/g, "$1")
    .replace(/`/g, "")
    .replace(/\*\*/g, "");

async function build(w, next) {
  const pres = new pptxgen();
  const C = THEME.colors;
  pres.layout = "LAYOUT_16x9"; // 10 x 5.625
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  pres.title = `Week ${w.n}: ${w.title}`;
  pres.author = THEME.name;

  pres.defineSlideMaster({
    title: "DARK_TITLE",
    background: { color: C.navy },
    objects: [
      {
        placeholder: {
          options: {
            name: "title",
            type: "title",
            x: 0.6,
            y: 1.55,
            w: 6.4,
            h: 1.5,
            fontSize: 33,
            bold: true,
            color: C.white,
            align: "left",
            valign: "bottom",
            margin: 0,
          },
          text: "",
        },
      },
      {
        placeholder: {
          options: {
            name: "body",
            type: "body",
            x: 0.6,
            y: 3.2,
            w: 6.4,
            h: 1.5,
            fontSize: 15.5,
            color: C.darkBody,
            align: "left",
            valign: "top",
            margin: 0,
          },
          text: "",
        },
      },
    ],
  });

  pres.defineSlideMaster({
    title: "CONTENT",
    background: { color: C.white },
    objects: [
      {
        placeholder: {
          options: {
            name: "title",
            type: "title",
            x: 0.5,
            y: 0.3,
            w: 9.0,
            h: 0.75,
            fontSize: 25,
            bold: true,
            color: C.navy,
            align: "left",
            valign: "middle",
            margin: 0,
          },
          text: "",
        },
      },
      {
        text: {
          text: `Week ${w.n}: ${w.title}`,
          options: { x: 0.5, y: 5.2, w: 7, h: 0.3, fontSize: 10, color: C.slate, margin: 0 },
        },
      },
    ],
    slideNumber: { x: 9.0, y: 5.2, w: 0.5, h: 0.3, fontSize: 10, color: C.slate, align: "right" },
  });

  const circle = (slide, x, y, d, label, fill, size, name) => {
    slide.addShape(pres.shapes.OVAL, {
      x,
      y,
      w: d,
      h: d,
      fill: { color: fill },
      line: { color: fill },
      objectName: name + " circle",
    });
    slide.addText(String(label), {
      x,
      y,
      w: d,
      h: d,
      align: "center",
      valign: "middle",
      fontSize: size,
      bold: true,
      color: C.white,
      margin: 0,
      isTextBox: true,
      objectName: name + " label",
    });
  };

  // 1. Title
  pres.addSection({ title: "Opening" });
  let s = pres.addSlide({ masterName: "DARK_TITLE", sectionTitle: "Opening" });
  s.addText(w.optional ? "OPTIONAL WEEK 0" : `WEEK ${w.n} OF 8`, {
    x: 0.6,
    y: 1.0,
    w: 4.5,
    h: 0.4,
    fontSize: 13,
    bold: true,
    color: C.amber,
    charSpacing: 3,
    margin: 0,
    isTextBox: true,
    objectName: "Week label",
  });
  s.addText(w.title, { placeholder: "title" });
  s.addText(w.summary, { placeholder: "body" });
  circle(s, 7.4, 1.55, 2.0, w.n, C.amber, 72, "Week number");
  s.addNotes(`This week: ${w.summary}`);

  // 2. Goals
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Opening" });
  s.addText(w.optional ? "Before Week 1 starts, you can" : "By Saturday, you can", { placeholder: "title" });
  const n = w.objectives.length;
  const rowH = Math.min(0.78, 3.9 / n);
  w.objectives.forEach((o, i) => {
    const y = 1.2 + i * rowH;
    circle(s, 0.6, y + (rowH - 0.45) / 2, 0.45, i + 1, C.amber, 14, `Goal ${i + 1}`);
    s.addText(o, {
      x: 1.3,
      y,
      w: 8.1,
      h: rowH,
      fontSize: n >= 6 ? 14.5 : 15.5,
      color: C.navy,
      valign: "middle",
      margin: 0,
      isTextBox: true,
      objectName: `Goal ${i + 1} text`,
    });
  });
  s.addNotes("Read these goals at the start of the week, and again at the end. Each one should feel easy by then.");

  // 3. Ideas
  pres.addSection({ title: "Lecture" });
  w.ideas.forEach((idea) => {
    s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Lecture" });
    s.addText(idea.title, { placeholder: "title" });
    if (idea.kind === "card") {
      s.addText(idea.text, {
        x: 0.5,
        y: 1.25,
        w: 5.3,
        h: 3.6,
        fontSize: 19.5,
        color: C.navy,
        valign: "top",
        margin: 0,
        paraSpaceAfter: 6,
        isTextBox: true,
        objectName: "Idea text",
      });
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, {
        x: 6.2,
        y: 1.25,
        w: 3.3,
        h: 3.6,
        rectRadius: 0.12,
        fill: { color: C.surface },
        line: { color: C.surface },
        objectName: "Example panel",
      });
      circle(s, 6.45, 1.5, 0.5, "e.g.", C.teal, 11, "Example");
      s.addText("Example", {
        x: 7.05,
        y: 1.5,
        w: 2.2,
        h: 0.5,
        fontSize: 14,
        bold: true,
        color: C.teal,
        valign: "middle",
        margin: 0,
        isTextBox: true,
        objectName: "Example heading",
      });
      s.addText(idea.example || "", {
        x: 6.45,
        y: 2.15,
        w: 2.85,
        h: 2.55,
        fontSize: 16,
        color: C.navy,
        valign: "top",
        margin: 0,
        isTextBox: true,
        objectName: "Example text",
      });
    } else if (idea.kind === "flow") {
      const steps = idea.steps;
      const m = steps.length;
      const gap = m >= 5 ? 0.25 : 0.35;
      const bw = (9.0 - gap * (m - 1)) / m;
      const longest = Math.max(...steps.map((t) => Math.max(...t.split(/\s+/).map((x) => x.length))));
      const fitWord = Math.floor(((bw - 0.14) * 72) / (longest * 0.53));
      const fs = Math.max(10, Math.min(m >= 6 ? 12 : m === 5 ? 12.5 : 14.5, fitWord));
      steps.forEach((st, i) => {
        const x = 0.5 + i * (bw + gap);
        circle(s, x + bw / 2 - 0.25, 1.3, 0.5, i + 1, C.amber, 14, `Step ${i + 1}`);
        s.addShape(pres.shapes.ROUNDED_RECTANGLE, {
          x,
          y: 2.0,
          w: bw,
          h: 1.65,
          rectRadius: 0.1,
          fill: { color: C.surface },
          line: { color: C.mint, width: 1 },
          objectName: `Step ${i + 1} box`,
        });
        s.addText(st, {
          x: x + 0.07,
          y: 2.0,
          w: bw - 0.14,
          h: 1.65,
          fontSize: fs,
          color: C.navy,
          align: "center",
          valign: "middle",
          margin: 0,
          isTextBox: true,
          objectName: `Step ${i + 1} text`,
        });
        if (i < m - 1) {
          s.addShape(pres.shapes.LINE, {
            x: x + bw + 0.05,
            y: 2.825,
            w: gap - 0.1,
            h: 0,
            line: { color: C.teal, width: 2, endArrowType: "triangle" },
            objectName: `Arrow ${i + 1}`,
          });
        }
      });
      s.addText(idea.caption, {
        x: 0.5,
        y: 4.0,
        w: 9.0,
        h: 0.9,
        fontSize: 15,
        italic: true,
        color: C.slate,
        align: "center",
        valign: "middle",
        margin: 0,
        isTextBox: true,
        objectName: "Flow caption",
      });
    } else if (idea.kind === "compare") {
      [idea.left, idea.right].forEach((side, i) => {
        const x = 0.5 + i * 4.65;
        const col = i === 0 ? C.amber : C.teal;
        s.addShape(pres.shapes.ROUNDED_RECTANGLE, {
          x,
          y: 1.3,
          w: 4.35,
          h: 3.4,
          rectRadius: 0.12,
          fill: { color: C.surface },
          line: { color: C.surface },
          objectName: `Column ${i + 1} panel`,
        });
        circle(s, x + 0.3, 1.5, 0.55, i === 0 ? "A" : "B", col, 16, `Column ${i + 1}`);
        s.addText(side[0], {
          x: x + 1.0,
          y: 1.5,
          w: 3.15,
          h: 0.55,
          fontSize: 17.5,
          bold: true,
          color: col,
          valign: "middle",
          margin: 0,
          isTextBox: true,
          objectName: `Column ${i + 1} heading`,
        });
        s.addText(side[1], {
          x: x + 0.3,
          y: 2.25,
          w: 3.8,
          h: 2.3,
          fontSize: 15.5,
          color: C.navy,
          valign: "top",
          margin: 0,
          isTextBox: true,
          objectName: `Column ${i + 1} text`,
        });
      });
    }
    if (idea.notes) s.addNotes(idea.notes);
  });

  // 4. Week at a glance
  pres.addSection({ title: "The week" });
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "The week" });
  s.addText("The week at a glance", { placeholder: "title" });
  const tw = 2.85;
  const th = 1.7;
  const tg = 0.225;
  w.days.forEach((d, i) => {
    const [day, title] = d;
    const col = i % 3;
    const row = Math.floor(i / 3);
    const x = 0.5 + col * (tw + tg);
    const y = 1.2 + row * (th + 0.2);
    const sat = day === "Saturday";
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x,
      y,
      w: tw,
      h: th,
      rectRadius: 0.1,
      fill: { color: sat ? C.cream : C.surface },
      line: { color: sat ? C.amber : C.surface, width: 1 },
      objectName: `${day} tile`,
    });
    s.addText(day, {
      x: x + 0.2,
      y: y + 0.15,
      w: 1.7,
      h: 0.4,
      fontSize: 15,
      bold: true,
      color: C.navy,
      valign: "middle",
      margin: 0,
      isTextBox: true,
      objectName: `${day} name`,
    });
    s.addText(dayHour(w, day), {
      x: x + tw - 0.95,
      y: y + 0.15,
      w: 0.75,
      h: 0.4,
      fontSize: 13,
      bold: true,
      color: sat ? C.amberDark : C.teal,
      align: "right",
      valign: "middle",
      margin: 0,
      isTextBox: true,
      objectName: `${day} hours`,
    });
    s.addText(title, {
      x: x + 0.2,
      y: y + 0.6,
      w: tw - 0.4,
      h: th - 0.75,
      fontSize: 13.5,
      color: C.navy,
      valign: "top",
      margin: 0,
      isTextBox: true,
      objectName: `${day} topic`,
    });
  });
  s.addText(w.optional ? "Self-paced (~7.5 hours total). Sunday: day off." : "Sunday: day off.", {
    x: 0.5,
    y: 4.82,
    w: 7,
    h: 0.3,
    fontSize: 12,
    italic: true,
    color: C.slate,
    margin: 0,
    isTextBox: true,
    objectName: "Sunday note",
  });
  s.addNotes("Monday to Friday is evening work; Saturday is the main lab day; Sunday is a day off.");

  // 5. Deliverable and checks (or Skip Week 0 panel)
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "The week" });
  const dueTitle = w.n === 8 ? "Done means" : w.optional ? "Ready for Week 1" : "Due Saturday";
  s.addText(dueTitle, { placeholder: "title" });
  const items = w.deliverable.map(plain);
  const dfs = items.length > 4 ? 11.5 : 14;
  const listH = w.office ? 2.9 : 3.8;
  s.addText(
    items.map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < items.length - 1 } })),
    {
      x: 0.5,
      y: 1.2,
      w: 5.4,
      h: listH,
      fontSize: dfs,
      color: C.navy,
      valign: "top",
      margin: 0,
      paraSpaceAfter: 5,
      isTextBox: true,
      objectName: "Deliverable list",
    }
  );
  if (w.office) {
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x: 0.5,
      y: 4.2,
      w: 5.4,
      h: 0.8,
      rectRadius: 0.08,
      fill: { color: C.officeBg },
      line: { color: C.amber, width: 1 },
      objectName: "Office hours box",
    });
    s.addText(`Saturday check-in: ${w.office}`, {
      x: 0.65,
      y: 4.25,
      w: 5.1,
      h: 0.7,
      fontSize: 11.5,
      color: C.navy,
      valign: "middle",
      margin: 0,
      isTextBox: true,
      objectName: "Office hours text",
    });
  }
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: 6.2,
    y: 1.2,
    w: 3.3,
    h: 3.8,
    rectRadius: 0.12,
    fill: { color: C.surface },
    line: { color: C.surface },
    objectName: "Checks panel",
  });
  if (w.checks && w.checks.length > 0) {
    circle(s, 6.45, 1.4, 0.5, "?", C.teal, 16, "Checks");
    s.addText("Explain out loud", {
      x: 7.05,
      y: 1.4,
      w: 2.3,
      h: 0.5,
      fontSize: 14,
      bold: true,
      color: C.teal,
      valign: "middle",
      margin: 0,
      isTextBox: true,
      objectName: "Checks heading",
    });
    const cfs = w.checks.length > 5 ? 11.5 : 13.5;
    s.addText(
      w.checks.map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < w.checks.length - 1 } })),
      {
        x: 6.45,
        y: 2.05,
        w: 2.85,
        h: 2.8,
        fontSize: cfs,
        color: C.navy,
        valign: "top",
        margin: 0,
        paraSpaceAfter: 3,
        isTextBox: true,
        objectName: "Checks list",
      }
    );
  } else {
    circle(s, 6.45, 1.4, 0.5, "✓", C.teal, 16, "Skip");
    s.addText("Skip Week 0 if...", {
      x: 7.05,
      y: 1.4,
      w: 2.3,
      h: 0.5,
      fontSize: 14,
      bold: true,
      color: C.teal,
      valign: "middle",
      margin: 0,
      isTextBox: true,
      objectName: "Skip heading",
    });
    const skip = [
      "Python 3.12 and VS Code already work on your Mac",
      "You already use git status, diff, commit and push with .gitignore",
      "You know chat vs. API vs. coding CLI billing and privacy basics",
    ];
    s.addText(
      skip.map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < skip.length - 1 } })),
      {
        x: 6.45,
        y: 2.05,
        w: 2.85,
        h: 2.8,
        fontSize: 13,
        color: C.navy,
        valign: "top",
        margin: 0,
        paraSpaceAfter: 4,
        isTextBox: true,
        objectName: "Skip list",
      }
    );
  }
  s.addNotes(
    w.checks && w.checks.length > 0
      ? "Tick each concept on the right only after explaining it out loud in under 2 minutes, with no notes, to someone outside tech." +
          (w.office ? " " + w.office : "")
      : "Experienced developers can check these items and start straight on Week 1."
  );

  // 6. Close
  pres.addSection({ title: "Close" });
  s = pres.addSlide({ masterName: "DARK_TITLE", sectionTitle: "Close" });
  if (next) {
    s.addText("NEXT WEEK", {
      x: 0.6,
      y: 1.0,
      w: 4,
      h: 0.4,
      fontSize: 13,
      bold: true,
      color: C.amber,
      charSpacing: 3,
      margin: 0,
      isTextBox: true,
      objectName: "Next label",
    });
    s.addText(`Week ${next.n}: ${next.title}`, { placeholder: "title" });
    s.addText(`${next.summary} Sunday is a day off.`, { placeholder: "body" });
    circle(s, 7.4, 1.55, 2.0, next.n, C.teal, 72, "Next week number");
  } else {
    s.addText("COURSE COMPLETE", {
      x: 0.6,
      y: 1.0,
      w: 4,
      h: 0.4,
      fontSize: 13,
      bold: true,
      color: C.amber,
      charSpacing: 3,
      margin: 0,
      isTextBox: true,
      objectName: "End label",
    });
    s.addText("You built it. Now keep it live.", { placeholder: "title" });
    s.addText("Open the app and the database the day before any interview. The Resources page lists what to learn next.", {
      placeholder: "body",
    });
    circle(s, 7.4, 1.55, 2.0, "8", C.teal, 72, "Final week number");
  }
  s.addNotes(
    next
      ? `Next week: ${next.summary}`
      : "After the course: start with Hugging Face's Agents Course, keep the app live, and post on LinkedIn every two weeks."
  );

  const file = path.join(OUT, fileName(w));
  await pres.writeFile({ fileName: file });
  return file;
}

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  for (let i = 0; i < weeks.length; i++) {
    const f = await build(weeks[i], weeks[i + 1]);
    console.log(f);
  }
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
