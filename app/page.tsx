"use client";

import { useState } from "react";
import { checkDocuments, FIELDS, oddOneOut, type Doc, type Field } from "../lib/check";
import { FIELD_NAMES, MESSAGES } from "../lib/messages";

const blank = (label: string): Doc => ({ label, name: "", father: "", dob: "" });
const EMPTY = ["Aadhaar", "Class 10 marksheet", "Bank passbook"].map(blank);
const EXAMPLE: Doc[] = [
  { label: "Aadhaar", name: "Rahul Kumar Singh", father: "Suresh Singh", dob: "05/08/2006" },
  { label: "Class 10 marksheet", name: "RAHUL KUMAR SINGH", father: "Shri Suresh Singh", dob: "08/05/2006" },
  { label: "Bank passbook", name: "Rahul Singh", father: "", dob: "05/08/2006" },
];

export default function Home() {
  const [docs, setDocs] = useState(EMPTY);
  const [checked, setChecked] = useState(false);
  const report = checkDocuments(docs);
  const problems = report.findings.filter((f) => f.result !== "same");

  const edit = (row: number, field: Field, value: string) => {
    setDocs(docs.map((d, i) => (i === row ? { ...d, [field]: value } : d)));
    setChecked(false);
  };
  const load = (next: Doc[], show: boolean) => { setDocs(next); setChecked(show); };

  return (
    <main>
      <header>
        <p className="brand">PrefileCheck</p>
        <h1>Form bharne se pehle apna naam milao</h1>
        <p>Har document me jaisa likha hai, bilkul waisa hi type karo. Aadhaar number mat likhna, uski zaroorat nahi hai.</p>
      </header>

      <form onSubmit={(e) => { e.preventDefault(); setChecked(true); }}>
        {docs.map((doc, row) => (
          <fieldset key={doc.label}>
            <legend>{doc.label}</legend>
            {FIELDS.map((field) => (
              <label key={field}>
                {FIELD_NAMES[field]}
                <input
                  value={doc[field]}
                  onChange={(e) => edit(row, field, e.target.value)}
                  placeholder={field === "dob" ? "05/08/2006" : ""}
                  autoComplete="off"
                  spellCheck={false}
                />
              </label>
            ))}
          </fieldset>
        ))}
        <div className="actions">
          <button type="submit">Farak dekho</button>
          <button type="button" className="plain" onClick={() => load(EXAMPLE, true)}>Example dekho</button>
          <button type="button" className="plain" onClick={() => load(EMPTY, false)}>Sab saaf karo</button>
        </div>
      </form>

      <section aria-live="polite">
        {checked && (report.findings.length === 0 ? (
          <h2>Kam se kam do documents bharo</h2>
        ) : (
          <>
            <h2>{problems.length === 0 ? "Jo bhara hai, usme koi farak nahi mila" : `${problems.length} jagah farak mila`}</h2>
            {problems.length > 0 && (
              <ul>
                {problems.map((f) => (
                  <li key={f.field + f.docs.join()}>
                    <h3>{FIELD_NAMES[f.field]}: {MESSAGES[f.result]}</h3>
                    <dl>
                      {f.docs.map((label, i) => <div key={label}><dt>{label}</dt><dd>{f.values[i]}</dd></div>)}
                    </dl>
                  </li>
                ))}
              </ul>
            )}
            {(["name", "father"] as const).map((field) => {
              const odd = oddOneOut(docs, field);
              return odd && <p key={field}><b>{FIELD_NAMES[field]}:</b> baaki do milte hain, sirf {odd} alag hai.</p>;
            })}
            {report.notChecked.length > 0 && <p>Check nahi hua: {report.notChecked.map((f) => FIELD_NAMES[f]).join(", ")}. Iske liye do documents me bharna hoga.</p>}
            <p className="note">Document badalwane se pehle apne college ya form ke official portal se poochho ki kaunsa document sahi mana jayega.</p>
          </>
        ))}
      </section>
      <footer>Tumhara data isi browser me check hota hai. Kahin bheja ya save nahi hota.</footer>
    </main>
  );
}
