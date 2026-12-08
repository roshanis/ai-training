// Builds one lecture deck per week from weeks.json.
const fs = require("fs");
const path = require("path");
const pptxgen = require("pptxgenjs");
// applyTheme writes the theme colours into each deck. Point APPLY_THEME at a copy of apply_theme.js, or leave it unset to skip that step.
const applyTheme = process.env.APPLY_THEME ? require(process.env.APPLY_THEME).applyTheme : async () => {};

const THEME = {
  name: "Prashant AI Course",
  headFontFace: "Inter",
  bodyFontFace: "Inter",
  colors: {
    dk1: "1B2A41", lt1: "FFFFFF", dk2: "1B2A41", lt2: "F4F6F8",
    accent1: "E8891C", accent2: "2A9D8F", accent3: "5C6B7A", accent4: "F6D7B0",
    accent5: "D7E9E6", accent6: "8A97A6", hlink: "2A9D8F", folHlink: "5C6B7A",
  },
};

const OUT = process.argv[2] || "/mnt/project-files/prashant-course";
const weeks = JSON.parse(fs.readFileSync(path.join(__dirname, "weeks.json"), "utf8"));
const HOURS = { Monday: "1.5 h", Tuesday: "1.5 h", Wednesday: "1.5 h", Thursday: "1.5 h", Friday: "1.5 h", Saturday: "4 h" };

function fileName(w) {
  return `Week${w.n}_${w.title.replace(/,/g, "").replace(/ /g, "_")}.pptx`;
}

// A link in the course text is written [label](url); slides show only the label.
const plain = (s) => s.replace(/\[([^\]]+)\]\([^)]+\)/g, "$1").replace(/`/g, "");

async function build(w, next) {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9"; // 10 x 5.625
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  pres.title = `Week ${w.n}: ${w.title}`;
  pres.author = "AI course for Prashant";
  const C = pres.SchemeColor;

  pres.defineSlideMaster({
    title: "DARK_TITLE",
    background: { color: C.text2 },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 1.55, w: 6.4, h: 1.5, fontSize: 34, bold: true, color: C.background1, align: "left", valign: "bottom", margin: 0 }, text: "" } },
      { placeholder: { options: { name: "body", type: "body", x: 0.6, y: 3.2, w: 6.4, h: 1.4, fontSize: 16, color: C.background2, align: "left", valign: "top", margin: 0 }, text: "" } },
    ],
  });
  pres.defineSlideMaster({
    title: "CONTENT",
    background: { color: C.background1 },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.3, w: 9.0, h: 0.75, fontSize: 26, bold: true, color: C.text1, align: "left", valign: "middle", margin: 0 }, text: "" } },
      { text: { text: `Week ${w.n}: ${w.title}`, options: { x: 0.5, y: 5.2, w: 7, h: 0.3, fontSize: 10, color: C.accent3, margin: 0 } } },
    ],
    slideNumber: { x: 9.0, y: 5.2, w: 0.5, h: 0.3, fontSize: 10, color: C.accent3, align: "right" },
  });

  const circle = (slide, x, y, d, label, fill, size, name) => {
    slide.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: fill }, line: { color: fill }, objectName: name + " circle" });
    slide.addText(String(label), { x, y, w: d, h: d, align: "center", valign: "middle", fontSize: size, bold: true, color: C.background1, margin: 0, isTextBox: true, objectName: name + " label" });
  };

  // 1. Title
  pres.addSection({ title: "Opening" });
  let s = pres.addSlide({ masterName: "DARK_TITLE", sectionTitle: "Opening" });
  s.addText(`WEEK ${w.n} OF 8`, { x: 0.6, y: 1.0, w: 4, h: 0.4, fontSize: 13, bold: true, color: C.accent1, charSpacing: 3, margin: 0, isTextBox: true, objectName: "Week label" });
  s.addText(w.title, { placeholder: "title" });
  s.addText(w.summary, { placeholder: "body" });
  circle(s, 7.4, 1.55, 2.0, w.n, C.accent1, 72, "Week number");
  s.addNotes(`This week: ${w.summary}`);

  // 2. Goals
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Opening" });
  s.addText("By Saturday, Prashant can", { placeholder: "title" });
  const n = w.objectives.length;
  const rowH = Math.min(0.78, 3.9 / n);
  w.objectives.forEach((o, i) => {
    const y = 1.2 + i * rowH;
    circle(s, 0.6, y + (rowH - 0.45) / 2, 0.45, i + 1, C.accent1, 14, `Goal ${i + 1}`);
    s.addText(o, { x: 1.3, y, w: 8.1, h: rowH, fontSize: 16, color: C.text1, valign: "middle", margin: 0, isTextBox: true, objectName: `Goal ${i + 1} text` });
  });
  s.addNotes("Read these goals at the start of the week, and again on Saturday. Each one should feel easy by then.");

  // 3. Ideas
  pres.addSection({ title: "Lecture" });
  w.ideas.forEach((idea, k) => {
    s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Lecture" });
    s.addText(idea.title, { placeholder: "title" });
    if (idea.kind === "card") {
      s.addText(idea.text, { x: 0.5, y: 1.25, w: 5.3, h: 3.6, fontSize: 21, color: C.text1, valign: "top", margin: 0, paraSpaceAfter: 6, isTextBox: true, objectName: "Idea text" });
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 6.2, y: 1.25, w: 3.3, h: 3.6, rectRadius: 0.12, fill: { color: C.background2 }, line: { color: C.background2 }, objectName: "Example panel" });
      circle(s, 6.45, 1.5, 0.5, "e.g.", C.accent2, 11, "Example");
      s.addText("Example", { x: 7.05, y: 1.5, w: 2.2, h: 0.5, fontSize: 14, bold: true, color: C.accent2, valign: "middle", margin: 0, isTextBox: true, objectName: "Example heading" });
      s.addText(idea.example || "", { x: 6.45, y: 2.15, w: 2.85, h: 2.55, fontSize: 17, color: C.text1, valign: "top", margin: 0, isTextBox: true, objectName: "Example text" });
    } else if (idea.kind === "flow") {
      const steps = idea.steps;
      const m = steps.length;
      const gap = m >= 5 ? 0.25 : 0.35;
      const bw = (9.0 - gap * (m - 1)) / m;
      const longest = Math.max(...steps.map(t => Math.max(...t.split(/\s+/).map(x => x.length))));
      const fitWord = Math.floor(((bw - 0.14) * 72) / (longest * 0.53));
      const fs = Math.max(10, Math.min(m >= 6 ? 12 : m === 5 ? 13 : 17, fitWord));
      steps.forEach((st, i) => {
        const x = 0.5 + i * (bw + gap);
        circle(s, x + bw / 2 - 0.25, 1.3, 0.5, i + 1, C.accent1, 14, `Step ${i + 1}`);
        s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 2.0, w: bw, h: 1.65, rectRadius: 0.1, fill: { color: C.background2 }, line: { color: C.accent5, width: 1 }, objectName: `Step ${i + 1} box` });
        s.addText(st, { x: x + 0.07, y: 2.0, w: bw - 0.14, h: 1.65, fontSize: fs, color: C.text1, align: "center", valign: "middle", margin: 0, isTextBox: true, objectName: `Step ${i + 1} text` });
        if (i < m - 1) {
          s.addShape(pres.shapes.LINE, { x: x + bw + 0.05, y: 2.825, w: gap - 0.1, h: 0, line: { color: C.accent2, width: 2, endArrowType: "triangle" }, objectName: `Arrow ${i + 1}` });
        }
      });
      s.addText(idea.caption, { x: 0.5, y: 4.0, w: 9.0, h: 0.9, fontSize: 17, italic: true, color: C.accent3, align: "center", valign: "middle", margin: 0, isTextBox: true, objectName: "Flow caption" });
    } else if (idea.kind === "compare") {
      [idea.left, idea.right].forEach((side, i) => {
        const x = 0.5 + i * 4.65;
        const col = i === 0 ? C.accent1 : C.accent2;
        s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.3, w: 4.35, h: 3.0, rectRadius: 0.12, fill: { color: C.background2 }, line: { color: C.background2 }, objectName: `Column ${i + 1} panel` });
        circle(s, x + 0.3, 1.5, 0.55, i === 0 ? "A" : "B", col, 16, `Column ${i + 1}`);
        s.addText(side[0], { x: x + 1.0, y: 1.5, w: 3.15, h: 0.55, fontSize: 19, bold: true, color: col, valign: "middle", margin: 0, isTextBox: true, objectName: `Column ${i + 1} heading` });
        s.addText(side[1], { x: x + 0.3, y: 2.25, w: 3.8, h: 2.0, fontSize: 18, color: C.text1, valign: "top", margin: 0, isTextBox: true, objectName: `Column ${i + 1} text` });
      });
    }
    if (idea.notes) s.addNotes(idea.notes);
  });

  // 4. Week at a glance
  pres.addSection({ title: "The week" });
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "The week" });
  s.addText("The week at a glance", { placeholder: "title" });
  const tw = 2.85, th = 1.75, tg = 0.225;
  w.days.forEach((d, i) => {
    const [day, title] = d;
    const col = i % 3, row = Math.floor(i / 3);
    const x = 0.5 + col * (tw + tg), y = 1.2 + row * (th + 0.2);
    const sat = day === "Saturday";
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: tw, h: th, rectRadius: 0.1, fill: { color: sat ? C.accent4 : C.background2 }, line: { color: sat ? C.accent1 : C.background2, width: 1 }, objectName: `${day} tile` });
    s.addText(day, { x: x + 0.2, y: y + 0.15, w: 1.7, h: 0.4, fontSize: 15, bold: true, color: C.text1, valign: "middle", margin: 0, isTextBox: true, objectName: `${day} name` });
    s.addText(HOURS[day] || "", { x: x + tw - 0.95, y: y + 0.15, w: 0.75, h: 0.4, fontSize: 13, bold: true, color: sat ? C.accent1 : C.accent2, align: "right", valign: "middle", margin: 0, isTextBox: true, objectName: `${day} hours` });
    s.addText(title, { x: x + 0.2, y: y + 0.6, w: tw - 0.4, h: th - 0.75, fontSize: 14, color: C.text1, valign: "top", margin: 0, isTextBox: true, objectName: `${day} topic` });
  });
  s.addText("Sunday: day off.", { x: 0.5, y: 4.85, w: 5, h: 0.3, fontSize: 12, italic: true, color: C.accent3, margin: 0, isTextBox: true, objectName: "Sunday note" });
  s.addNotes("Monday to Friday is about 1.5 hours each evening. Saturday is about 4 hours, mostly for building. Sunday is a day off. The day-by-day steps are in this week's tab of the plan.");

  // 5. Deliverable and checks
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "The week" });
  s.addText(w.n === 8 ? "Done means" : "Due Saturday", { placeholder: "title" });
  const items = w.deliverable.map(plain);
  const dfs = items.length > 4 ? 12 : 15;
  s.addText(items.map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < items.length - 1 } })), { x: 0.5, y: 1.2, w: 5.4, h: 3.8, fontSize: dfs, color: C.text1, valign: "top", margin: 0, paraSpaceAfter: 6, isTextBox: true, objectName: "Deliverable list" });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 6.2, y: 1.2, w: 3.3, h: 3.8, rectRadius: 0.12, fill: { color: C.background2 }, line: { color: C.background2 }, objectName: "Checks panel" });
  circle(s, 6.45, 1.4, 0.5, "?", C.accent2, 16, "Checks");
  s.addText("Explain out loud", { x: 7.05, y: 1.4, w: 2.3, h: 0.5, fontSize: 14, bold: true, color: C.accent2, valign: "middle", margin: 0, isTextBox: true, objectName: "Checks heading" });
  const cfs = w.checks.length > 5 ? 12 : 14;
  s.addText(w.checks.map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < w.checks.length - 1 } })), { x: 6.45, y: 2.05, w: 2.85, h: 2.8, fontSize: cfs, color: C.text1, valign: "top", margin: 0, paraSpaceAfter: 3, isTextBox: true, objectName: "Checks list" });
  s.addNotes("Each concept on the right is in the Explain-it checklist tab. Tick it only after explaining it out loud in under 2 minutes, with no notes, to someone outside tech." + (w.office ? " " + w.office + " Saturday, 8:30 AM in Minneapolis, 8:00 PM in India." : ""));

  // 6. Close
  pres.addSection({ title: "Close" });
  s = pres.addSlide({ masterName: "DARK_TITLE", sectionTitle: "Close" });
  if (next) {
    s.addText("NEXT WEEK", { x: 0.6, y: 1.0, w: 4, h: 0.4, fontSize: 13, bold: true, color: C.accent1, charSpacing: 3, margin: 0, isTextBox: true, objectName: "Next label" });
    s.addText(`Week ${next.n}: ${next.title}`, { placeholder: "title" });
    s.addText((w.office ? w.office + " " : "") + "Sunday is a day off.", { placeholder: "body" });
    circle(s, 7.4, 1.55, 2.0, next.n, C.accent2, 72, "Next week number");
  } else {
    s.addText("COURSE COMPLETE", { x: 0.6, y: 1.0, w: 4, h: 0.4, fontSize: 13, bold: true, color: C.accent1, charSpacing: 3, margin: 0, isTextBox: true, objectName: "End label" });
    s.addText("You built it. Now keep it live.", { placeholder: "title" });
    s.addText("Open the app and the database the day before any interview. The Resources tab lists what to learn next.", { placeholder: "body" });
    circle(s, 7.4, 1.55, 2.0, "8", C.accent2, 72, "Final week number");
  }
  s.addNotes(next ? `Next week: ${next.summary}` : "After the course: start with Hugging Face's Agents Course, keep the app live, and post on LinkedIn every two weeks.");

  const file = path.join(OUT, fileName(w));
  await pres.writeFile({ fileName: file });
  await applyTheme(file, THEME);
  return file;
}

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  for (let i = 0; i < weeks.length; i++) {
    const f = await build(weeks[i], weeks[i + 1]);
    console.log(f);
  }
})().catch((e) => { console.error(e); process.exit(1); });
