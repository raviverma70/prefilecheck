import type { Finding, Field } from "./check";

export const FIELD_NAMES: Record<Field, string> = { name: "Naam", father: "Pita ka naam", dob: "Janm tithi" };

export const MESSAGES: Record<Finding["result"], string> = {
  same: "Bilkul same hai",
  format: "Naam same hai, sirf chhote-bade akshar, dot ya space ka farak hai",
  title: "Ek me Shri, Smt ya Km jaisa shabd laga hai",
  "short-form": "Mohammad alag tarah se likha hai, jaise Md ya Mohd",
  joined: "Ek me shabd jude hue hain, doosre me alag",
  order: "Shabd same hain, par aage-peeche hain",
  initial: "Ek me poora shabd hai, doosre me sirf pehla akshar",
  "missing-word": "Ek me koi shabd kam hai",
  spelling: "Spelling alag hai",
  different: "Dono alag hain",
  "other-script": "Abhi sirf English akshar compare hote hain. Dono naam English me likho",
  "day-month-swapped": "Din aur mahina ulte lag rahe hain",
  invalid: "Tarikh samajh nahi aayi. 05/08/2006 jaise likho",
};
