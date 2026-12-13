/** Password rules, shown live as the user types. */
export const PASSWORD_RULES = [
  { label: "At least 8 characters", test: (v: string) => v.length >= 8 },
  { label: "One letter (a–z)", test: (v: string) => /[a-zA-Z]/.test(v) },
  { label: "One number (0–9)", test: (v: string) => /\d/.test(v) },
  { label: "One special character (!@#$…)", test: (v: string) => /[^a-zA-Z0-9]/.test(v) },
];

export const passwordOk = (v: string) => PASSWORD_RULES.every((r) => r.test(v));

/** Institution ID: 2 digits + 2-letter department code + 5 digits. e.g. 23CS10482 */
export const INSTITUTION_PATTERN = /^\d{2}[A-Za-z]{2}\d{5}$/;
export const institutionOk = (v: string) => INSTITUTION_PATTERN.test(v.trim());
