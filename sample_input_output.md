# Sample Fake News Input and Output

## Sample Input

```txt
URGENT! Government has announced free scholarships and laptops for every student.
Share this message now before midnight or your name will not be included.
Click the unknown link and send your CNIC to confirm.
```

## Sample Output

```json
{
  "authenticity_score": 18,
  "label": "Likely Fake",
  "confidence": "Medium",
  "reasoning": "The message uses urgent language, asks users to share quickly, provides no official source, and requests sensitive information such as CNIC. These are common misinformation and scam patterns. The result is advisory and should be verified from official sources.",
  "red_flags": [
    "No clear official source or link is provided.",
    "The message pressures users to share before a deadline.",
    "It asks for sensitive information such as CNIC.",
    "The wording uses emotional urgency.",
    "The claim should be verified through official scholarship or government portals."
  ],
  "verification_checklist": [
    "Check official government and scholarship websites.",
    "Search the exact claim on credible news outlets.",
    "Do not submit CNIC or personal data through unknown links.",
    "Look for official press releases.",
    "Ask the university administration if the claim is student-related."
  ],
  "suggested_sources": [
    "Official government portals",
    "University official website or notice board",
    "HEC official website",
    "Credible Pakistani news outlets",
    "Fact-checking organizations"
  ],
  "safe_rewrite": "An unverified message is circulating about scholarships and laptops for students. Please do not share personal information or forward the message until it is confirmed through official government, HEC, or university sources.",
  "awareness_tips": [
    "Do not trust urgent messages without sources.",
    "Never share CNIC or OTP through unknown links.",
    "Verify scholarships from official portals.",
    "Avoid forwarding claims that pressure you to act immediately."
  ]
}
```
