# Standards and house style guides: rules that a linter could check

State: December 2026. Scope: formal standards and house style guides for technical and software documentation in English. Word lists, prose linters, Strunk, Williams, the basics of plainlanguage.gov and the popular length thresholds are in [style_guides_and_linters.md](../Lint%20rules%20for%20readable%20prose/style_guides_and_linters.md) and are not repeated here.

Marks:

- **[SR]** = known only through a search result; the page itself was not opened. All other sources were opened, and the sections used here were read.
- **[yes]** = decidable from Markdown text. **[hint]** = decidable only as a hint, with many false alarms or misses. **[no]** = needs meaning, a parser or a human.
- Sources were read at a revision from before 30 November 2022, unless the text says otherwise. Exceptions: ASD-STE100 Issue 9 (2025), ISO 24495-1 (2023), the Kubernetes branch for release 1.25 (last commit March 2024), the Microsoft repository (last commit 2024, pages dated 2018 and 2019), and the live Google and Apple pages.
- **Own count** = counted for these notes in 1,625 pages of praised or widely used documentation (method in the last section).

## 1. What do the formal standards say, rule by rule?

### Takeaway

The standards agree on a small set of rules for procedures: one instruction per sentence, the command form, the condition before the command, the warning before the step, and no instructions inside notes. Most of these leave traces in Markdown structure; the rules on approved words and tenses need a dictionary or a tagger.

### Cited Findings

#### ASD-STE100, Simplified Technical English

Issue 9 is from 15 January 2025, with 53 rules in 9 sections; the rules used here also existed in earlier issues. The official PDF could not be opened. The wording below comes from search excerpts of [the official issue, SR](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf), and the numbers were compared with [a paraphrase of all rules from 2026](https://github.com/sysmatt/ste-rules/blob/c18369e275a6873e09a417ac93219499190a2059/STE100-writing-rules.md).

| Rule | Content | Reason given | Check |
| --- | --- | --- | --- |
| 1.1 to 1.14 | Approved words only, each with one meaning and one part of speech. One name per thing. Quoted interface text stays unchanged. | – | [no] without the dictionary |
| 2.1 | At most 3 words in a noun cluster | – | [hint] with a tagger |
| 2.2 | Write a longer official name in full once, then use a short form | – | [hint] |
| 3.1 to 3.5 | Simple tenses only; no perfect or progressive; -ing only as a technical noun or modifier | Other -ing forms make sentences ambiguous (paraphrase) | [hint] |
| 3.6 | Active voice always in procedures; passive in descriptions only if the agent is unknown | – | [hint] |
| 4.2, 4.5 | Do not drop words, articles or "that"; no contractions | "That" shows where the clause starts and helps translation (paraphrase, GR-1) | contractions [yes], dropped articles [hint] |
| 4.3 | Vertical list for complex text: colon before it, items on the same grammatical level, instructions and descriptions not mixed | – | [hint] |
| 5.1 | At most 20 words per sentence in a procedure | – | [yes] |
| 5.2 | One instruction per sentence, unless the actions happen at the same time | – | [hint] |
| 5.3 | Instructions in the imperative | – | [hint] |
| 5.4 | A condition that the reader needs comes first, then a comma, then the command | – | [hint] |
| 5.5 | A note gives information only: no instruction, requirement, limit, tolerance or result of a step. Limits and results stand directly after the action in the step. What prevents damage belongs in a warning or caution. | – | [hint] |
| 6.1, 6.5 | One topic per sentence and per paragraph, information given gradually, no commands in descriptive text | – | [no], commands [hint] |
| 6.3, 6.6 | At most 25 words per sentence and 6 sentences per paragraph in descriptions | Descriptions are more complex than steps | [yes] |
| 7.1 | WARNING for injury or death, CAUTION for damage to things | – | [no] |
| 7.2, 7.3 | A warning starts with a clear command or condition and names the risk | A known risk makes the reader more careful | [hint] |
| 8.1 | No semicolons | – | [yes] |
| 8.4 to 8.7 | Word count: a number, a unit, a quoted text, a parenthesis and a hyphenated word each count as one word | – | [yes] |
| 9.3, GR-6 | No phrasal verbs with a meaning of their own, no Latin abbreviations | Phrasal verbs are ambiguous for non-native readers and translators (paraphrase) | lists [yes] |

- The standard itself says that a checker cannot find out whether the first sentence of a paragraph is its topic sentence. [Official issue, SR](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf)
- Evidence for the whole rule set, not for single rules: 175 aircraft mechanics worked with 16 workcards; the benefit was largest for hard cards and non-native readers. [Chervak, Drury & Ouellette 1996, SR](https://journals.sagepub.com/doi/10.1177/154193129604000502). A later study by Drury and others in four world regions found no consistent effect. [SR](https://www.researchgate.net/publication/233154643)

#### ISO 24495-1:2023, plain language

- 5.3.2 familiar words. 5.3.3 familiar sentence structures and none that can be read in two ways. 5.3.4 one idea per sentence, with varied sentence length. 5.3.5 one topic per paragraph with clear connections. [Sample of the standard, SR](https://cdn.standards.iteh.ai/samples/78907/d194fac21d6a45f38bfcfec9657f7498/ISO-24495-1-2023.pdf). Only sentence length is [yes]; the rest is [no].

#### IEC/IEEE 82079-1:2019, instructions for use

- "In step-by-step instructions, warning messages shall be given in the context in which a hazard is likely to occur", and a warning between steps should not distract from the steps. [VDE preview, SR](https://assets.vde-verlag.de/iec-normen/preview-pdf/info_iecieee82079-1%7Bed2.0%7Db.pdf) [hint]
- DANGER, WARNING and CAUTION are for persons, NOTICE is for property. [Instrktiv, SR](https://instrktiv.com/en/82079/) Software guides use "Warning" for data loss, so the ranks do not carry over. [no]

#### MIL-STD-38784, technical manuals

All points from search excerpts of [Revision B, 2020, SR](https://cvgstrategy.com/wp-content/uploads/2023/04/MIL-STD-38784B.pdf) and [Revision A, 2011, SR](https://cvgstrategy.com/wp-content/uploads/2013/08/MIL-STD-38784A.pdf).

- Warnings, cautions and notes are short and "shall not contain procedural steps". [hint]
- When several apply, the order is warnings, cautions, notes. They stand before the paragraph or step that they concern. [yes] for the order, [hint] for the position.
- They state the hazard and what happens if it is ignored, unless that is obvious. [hint]
- Substeps go down at most 4 levels, and every subdivision has at least two items. [yes]
- Steps have no titles. [hint]

#### RFC 7322 (2014), RFC 2119 (1997), RFC 8174 (2017)

| Section | Rule | Reason given | Check |
| --- | --- | --- | --- |
| [7322 §3.1](https://www.rfc-editor.org/rfc/rfc7322) | American or British spelling, but the same throughout | – | [yes] |
| 7322 §3.3 | Example domain names come from the reserved list | "to avoid accidental conflicts" | [yes] |
| 7322 §3.5 | Every reference is cited and every citation has a reference; refer to sections, not pages | – | [yes] |
| 7322 §3.6 | Expand an abbreviation in titles and at first use, with the short form in parentheses after it. Very common ones (TCP, IP, HTTP) are exempt. | – | [yes] with an exception list |
| 7322 §4 | Fixed section order, with required sections | – | [yes] per document type |
| 7322 §4.3 | The abstract is "complete in itself" and has no citations. Copying the introduction makes it "both incomplete and redundant". | It appears alone in announcements and indexes | citations [yes] |
| 7322 §4.8.1 | The introduction comes first and explains motivation and applicability | – | position [yes] |
| 7322 §4.8.2 | If the capitalised key words are used, cite RFC 2119 in or after the introduction; otherwise define them | – | [yes] |
| [2119 §6](https://www.rfc-editor.org/rfc/rfc2119) | Use the key words "with care and sparingly", only where interoperation or harm is at stake | They are requirements, not style | [hint] |
| [8174 §2](https://www.rfc-editor.org/rfc/rfc8174) | Only the capitalised form has the special meaning | It "aims to reduce the ambiguity" | [yes] for a mix |

#### W3C Manual of Style (2021)

- Informative sections, examples and notes contain no RFC 2119 key words. [W3C Manual of Style](https://github.com/w3c/manual-of-style/blob/fdada3211880c24e7957f46137686ca4aad3b477/index.html) [yes], if examples and notes are marked.
- Spell out acronyms at first occurrence; expand contractions; delete repeated words; break long sentences; example addresses use the reserved names; a visible address and its link target are the same. [W3C Manual of Style](https://github.com/w3c/manual-of-style/blob/fdada3211880c24e7957f46137686ca4aad3b477/index.html) The last three are [yes].

#### US Federal Plain Language Guidelines, points not in the earlier note

- Condition and main clause: there is no absolute rule. A short condition may come first if that keeps the reader from a wrong start. A long condition with a short main clause goes last. If both are long, announce the condition and put it at the end. Several conditions become a list. [Main idea before exceptions](https://github.com/GSA/plainlanguage.gov/blob/72adc55f3c65fdacf69a76de98959cf32a3bdd80/_pages/guidelines/organize/place-the-main-idea-before-exceptions-and-conditions.md) [hint]
- A sentence that starts with "Except" will "almost certainly force the reader to reread" it, because the exception comes before the rule. [Same page](https://github.com/GSA/plainlanguage.gov/blob/72adc55f3c65fdacf69a76de98959cf32a3bdd80/_pages/guidelines/organize/place-the-main-idea-before-exceptions-and-conditions.md) [yes]
- Definitions: use them rarely, never for common words, and never with an unusual meaning. [Minimize definitions](https://github.com/GSA/plainlanguage.gov/blob/72adc55f3c65fdacf69a76de98959cf32a3bdd80/_pages/guidelines/words/minimize-definitions.md) [no]
- Abbreviations: at most three in a document, better two; do not define those that everyone knows. [Minimize abbreviations](https://github.com/GSA/plainlanguage.gov/blob/72adc55f3c65fdacf69a76de98959cf32a3bdd80/_pages/guidelines/words/minimize-abbreviations.md) [yes], but far too strict for software.
- Cross-references: at most one per section, at the end of the passage, with a hint on what is there. No reference that leads back to the same section (a "boomerang"). [Minimize cross-references](https://github.com/GSA/plainlanguage.gov/blob/72adc55f3c65fdacf69a76de98959cf32a3bdd80/_pages/guidelines/design/minimize-cross-references.md) Count and self-reference are [yes].
- Order: time order for processes, the general before the exceptions, at most three levels. [Organize](https://github.com/GSA/plainlanguage.gov/blob/72adc55f3c65fdacf69a76de98959cf32a3bdd80/_pages/guidelines/organize/make-it-easy-to-follow.md) Levels are [yes].

#### DITA 1.3 as a standard

DITA is an OASIS standard; its rules are in section 3.

### Inferences

- STE 5.2, 5.4, 5.5 and 7.2 ask for a decision on whether a sentence is a command. In step lists a list of about 110 verbs decides this well enough for a hint. Outside lists it does not.
- STE 5.5 and MIL-STD-38784 give two independent sources for one rule that Markdown shows clearly: a command inside a note. It is the best new rule from the formal standards.
- The STE word-count rules (8.4 to 8.7) are useful for any length rule: a code span, a path or a parenthesis should count as one word.

### Gaps

- The PDFs at asd-ste100.org, iso.org, iteh.ai, cvgstrategy.com and vde-verlag.de were blocked here. STE, ISO, IEC and MIL-STD quotes should be compared with the originals before anybody publishes them.
- ISO/IEC/IEEE 26514 (2008, 2022): only the scope and the existence of checklists were confirmed. 26515 was not searched.
- NASA SP-7084 (McCaskill 1990): only [the catalogue entry](https://ntrs.nasa.gov/citations/19900017394) was found, no text.
- The general style section of MIL-STD-38784 was not obtained.

## 2. What do software style guides ask for beyond word lists?

### Takeaway

They give detailed, mostly structural rules for steps, code samples, lists, tables, admonitions and reference entries. The reasons are practical: readers scan, readers copy code, and translators need complete sentences.

### Cited Findings

#### Steps and procedures

- One action per step. [Red Hat modular docs](https://github.com/redhat-documentation/modular-docs/blob/118ecdd95477534f610bb7aac44f9bd94c29a65e/modular-docs-manual/content/topics/creating_procedure_modules.adoc); [Microsoft](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/main/styleguide/procedures-instructions/writing-step-by-step-instructions.md), which allows short steps in the same place to be combined. [hint]
- Say where before you say what: "Always use location, then action". [GitLab](https://github.com/gitlabhq/gitlabhq/blob/v15.6.0/doc/development/documentation/styleguide/index.md); [Microsoft](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/main/styleguide/procedures-instructions/writing-step-by-step-instructions.md): "Make sure the customer knows where the action should take place before you describe the action." [Google, SR](https://developers.google.com/style/procedures) [hint]
- Conditions before instructions. [Google highlights, SR](https://developers.google.com/style/highlights) [hint]
- A reason goes to the start of the step ("To view the changes, …"), because "This helps the user scan more quickly". Do not write "Select **Save** for the changes to take effect". [GitLab](https://github.com/gitlabhq/gitlabhq/blob/v15.6.0/doc/development/documentation/styleguide/index.md) [hint]
- An optional step starts with "Optional.". [GitLab](https://github.com/gitlabhq/gitlabhq/blob/v15.6.0/doc/development/documentation/styleguide/index.md); ["Optional:" at Google, SR](https://developers.google.com/style/procedures) [yes]
- A procedure with one step gets a bullet, not a number. [Microsoft](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/main/styleguide/procedures-instructions/writing-step-by-step-instructions.md), [Red Hat](https://github.com/redhat-documentation/modular-docs/blob/118ecdd95477534f610bb7aac44f9bd94c29a65e/modular-docs-manual/content/topics/creating_procedure_modules.adoc), [Google, SR](https://developers.google.com/style/procedures) [yes]
- At most seven steps. [Microsoft](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/main/styleguide/procedures-instructions/writing-step-by-step-instructions.md) [yes]
- Include the final action, such as pressing OK. [Microsoft](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/main/styleguide/procedures-instructions/writing-step-by-step-instructions.md) [no]
- A procedure is complete with title, introduction (what and why), prerequisites, steps, verification with expected output, and further resources. [Red Hat modular docs](https://github.com/redhat-documentation/modular-docs/blob/118ecdd95477534f610bb7aac44f9bd94c29a65e/modular-docs-manual/content/topics/creating_procedure_modules.adoc) Presence of parts is [yes] on typed pages.
- Prerequisites are states that are already true, not commands, and parallel in form. [Red Hat](https://github.com/redhat-documentation/supplementary-style-guide/blob/25ca037dea6f67e772e0682342bc99c7b317d3ca/supplementary_style_guide/style_guidelines/structure.adoc) [hint]
- Pages with steps and pages with concepts are separate; a concept page has no step sequences. [Kubernetes](https://github.com/kubernetes/website/blob/8eb33afd12b1820c90a19c27d7a059006285c7e9/content/en/docs/contribute/style/page-content-types.md) [hint]

#### Code samples and commands

- A sentence introduces each sample. [Google, SR](https://developers.google.com/style/code-samples); [MDN](https://github.com/mdn/content/blob/3c7952277be68c0dafa53b18f535adb33a435181/files/en-us/mdn/writing_guidelines/page_structures/code_examples/index.md) also asks for a heading for each example and an explanation of the result after it. [yes] for position, [no] for content.
- "When showing a command, explain the command first by talking about what it does. Then show the command. Then show its output in a separate output block". [DigitalOcean template](https://github.com/do-community/do-article-templates/blob/5971beb23dee20c2618149ae7337debfcb624c0e/software_development_tutorial_template.md.txt) [hint]
- No `$` prompt in commands, and the output in a separate block ("The output is similar to this:"). [Kubernetes](https://github.com/kubernetes/website/blob/8eb33afd12b1820c90a19c27d7a059006285c7e9/content/en/docs/contribute/style/style-guide.md) [yes]
- Explain every placeholder after the sample. [Google, SR](https://developers.google.com/style/placeholders). Placeholder form: `<value_name>` at [Red Hat](https://github.com/redhat-documentation/supplementary-style-guide/blob/25ca037dea6f67e772e0682342bc99c7b317d3ca/supplementary_style_guide/style_guidelines/formatting.adoc), `<your_…>` at [GitLab](https://github.com/gitlabhq/gitlabhq/blob/v15.6.0/doc/development/documentation/styleguide/index.md). [yes] for the name, [hint] for the explanation.
- Mark omitted code with a comment, not with an ellipsis. [Google, SR](https://developers.google.com/style/code-samples) [yes]
- Example code must be safe, because "Readers will copy and paste the code sample into their own code and may put it into production." [MDN](https://github.com/mdn/content/blob/3c7952277be68c0dafa53b18f535adb33a435181/files/en-us/mdn/writing_guidelines/writing_style_guide/code_style_guide/index.md) The Rust API guidelines give the same reason ("copied verbatim") for `?` instead of `unwrap`. [C-QUESTION-MARK](https://github.com/rust-lang/api-guidelines/blob/8486acc2b2fe856f3ffabb6736e28d18656f1943/src/documentation.md) [hint] per language
- Reserved example domains, and no real tokens. [GitLab](https://github.com/gitlabhq/gitlabhq/blob/v15.6.0/doc/development/documentation/styleguide/index.md), [RFC 7322 §3.3](https://www.rfc-editor.org/rfc/rfc7322), [W3C](https://github.com/w3c/manual-of-style/blob/fdada3211880c24e7957f46137686ca4aad3b477/index.html) [yes]
- Say in the text that a command needs root; do not rely on the `#` prompt. [Red Hat](https://github.com/redhat-documentation/supplementary-style-guide/blob/25ca037dea6f67e772e0682342bc99c7b317d3ca/supplementary_style_guide/style_guidelines/code-commands.adoc) [yes]

#### Examples

- "Everything should have examples." [Rust RFC 1574](https://github.com/rust-lang/rfcs/blob/8d5464536b47165c6ddc2d51e5667a482b5c164a/text/1574-more-api-documentation-conventions.md). An example shows why somebody would use the item, not only how. [C-EXAMPLE](https://github.com/rust-lang/api-guidelines/blob/8486acc2b2fe856f3ffabb6736e28d18656f1943/src/documentation.md) Presence is [yes].
- Three examples are a good goal for a manual page: trivial, serious, in-depth. A trivial one is better than none. A bad one, with an apology such as "but really it should never be done that way", is worse than none, because readers copy it. [FreeBSD primer](https://github.com/freebsd/freebsd-doc/blob/6daad0b76d5ecfef4b50027fcd9826362fc5d867/documentation/content/en/books/fdp-primer/writing-style/_index.adoc) Apologies are [yes] with a phrase list.
- For every REST method: request, attribute table, cURL example, response description, response example. [GitLab](https://github.com/gitlabhq/gitlabhq/blob/v15.6.0/doc/development/documentation/restful_api_styleguide.md) [yes] on typed pages

#### Lists and tables

- A list has 2 to 7 items, parallel in form, introduced by a heading, a full sentence or a fragment with a colon. [Microsoft](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/main/styleguide/scannable-content/lists.md) Count and position are [yes], parallel form is [hint].
- All items are full sentences or all are fragments. [GitLab](https://github.com/gitlabhq/gitlabhq/blob/v15.6.0/doc/development/documentation/styleguide/index.md) [hint]
- Do not begin a sentence before a list and finish it in the items. [Microsoft](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/main/styleguide/scannable-content/lists.md), because translation breaks it. [hint]
- Ordered lists only for sequences. [GitLab](https://github.com/gitlabhq/gitlabhq/blob/v15.6.0/doc/development/documentation/styleguide/index.md) [hint]
- No empty table cells; write "Not applicable" or "None". [Microsoft](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/main/styleguide/scannable-content/tables.md), [GitLab](https://github.com/gitlabhq/gitlabhq/blob/v15.6.0/doc/development/documentation/styleguide/index.md) ("N/A") [yes]
- A table is introduced by a full sentence; the identifying item is in the first column; the heading and the cell do not form one sentence. [Microsoft](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/main/styleguide/scannable-content/tables.md) Introduction is [yes].
- No table inside a numbered procedure. [Google, SR](https://developers.google.com/style/tables) [yes]

#### Notes and warnings

- "Use them sparingly, and never have an alert box immediately follow another alert box." [GitLab](https://github.com/gitlabhq/gitlabhq/blob/v15.6.0/doc/development/documentation/styleguide/index.md) [yes]
- Few admonitions, not close together, with no procedure inside. A WARNING explains problem, cause and solution. [Red Hat](https://github.com/redhat-documentation/supplementary-style-guide/blob/25ca037dea6f67e772e0682342bc99c7b317d3ca/supplementary_style_guide/style_guidelines/structure.adoc) [yes] for distance, [hint] for content

#### Headings

- Task title: verb and noun. [GitLab](https://github.com/gitlabhq/gitlabhq/blob/v15.6.0/doc/development/documentation/topic_types/task.md); [bare infinitive at Google, SR](https://developers.google.com/style/headings). Red Hat uses the -ing form. [Red Hat](https://github.com/redhat-documentation/modular-docs/blob/118ecdd95477534f610bb7aac44f9bd94c29a65e/modular-docs-manual/content/topics/creating_procedure_modules.adoc) Microsoft only asks for parallel form. [Microsoft](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/main/styleguide/procedures-instructions/writing-step-by-step-instructions.md) [hint]
- Concept title: a noun. [GitLab](https://github.com/gitlabhq/gitlabhq/blob/v15.6.0/doc/development/documentation/topic_types/concept.md), [Red Hat](https://github.com/redhat-documentation/modular-docs/blob/118ecdd95477534f610bb7aac44f9bd94c29a65e/modular-docs-manual/files/TEMPLATE_CONCEPT_concept-explanation.adoc) [hint]
- A sub-heading does not repeat the page title: "Troubleshooting", not "Troubleshooting merge requests". [GitLab](https://github.com/gitlabhq/gitlabhq/blob/v15.6.0/doc/development/documentation/topic_types/index.md) [yes]
- No step numbers in headings. [GitLab](https://github.com/gitlabhq/gitlabhq/blob/v15.6.0/doc/development/documentation/styleguide/index.md) [yes]. DigitalOcean does the opposite ("Step 1 — …"). [Template](https://github.com/do-community/do-article-templates/blob/5971beb23dee20c2618149ae7337debfcb624c0e/software_development_tutorial_template.md.txt)

#### Abbreviations, numbers, references

- Do not introduce an acronym that is used only once. [Microsoft](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/main/styleguide/acronyms.md), with an exception for search engines [yes]
- Expand at first mention. [MDN](https://github.com/mdn/content/blob/3c7952277be68c0dafa53b18f535adb33a435181/files/en-us/mdn/writing_guidelines/writing_style_guide/index.md), [FreeBSD](https://github.com/freebsd/freebsd-doc/blob/6daad0b76d5ecfef4b50027fcd9826362fc5d867/documentation/content/en/books/fdp-primer/writing-style/_index.adoc), [RFC 7322 §3.6](https://www.rfc-editor.org/rfc/rfc7322), [W3C](https://github.com/w3c/manual-of-style/blob/fdada3211880c24e7957f46137686ca4aad3b477/index.html) [yes]
- Define each special term when it is first used. [GNU standards](https://github.com/coreutils/gnulib/blob/0ad3ea4951f77835d02180021589f3a849d885f2/doc/standards.texi) [hint]
- No sentence starts with a numeral. [Microsoft](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/main/styleguide/numbers.md) [yes]
- No pages that only list links. [GitLab](https://github.com/gitlabhq/gitlabhq/blob/v15.6.0/doc/development/documentation/topic_types/index.md) [yes]
- Give critical information in place, not only as a link. [Red Hat](https://github.com/redhat-documentation/supplementary-style-guide/blob/25ca037dea6f67e772e0682342bc99c7b317d3ca/supplementary_style_guide/style_guidelines/links.adoc) [no]

#### Error messages and troubleshooting

- The heading holds the error message or a part of it, under 70 characters. Then the cause ("This issue occurs when…") and the workaround. The section comes last on the page. [GitLab](https://github.com/gitlabhq/gitlabhq/blob/v15.6.0/doc/development/documentation/topic_types/troubleshooting.md) [yes] for order and length, [hint] for cause and remedy
- Message form: `file:line: message`, no capital after the program name, no final period. "Illegal" only for breaches of law, otherwise "invalid". [GNU standards](https://github.com/coreutils/gnulib/blob/0ad3ea4951f77835d02180021589f3a849d885f2/doc/standards.texi) [yes] in code, not in prose
- Release notes: "Before this update… With this update…" for a fix; the imperative for a workaround. [Red Hat](https://github.com/redhat-documentation/supplementary-style-guide/blob/25ca037dea6f67e772e0682342bc99c7b317d3ca/supplementary_style_guide/style_guidelines/release-notes.adoc) [hint]

#### API reference entries

| Source | Rule | Check |
| --- | --- | --- |
| [Microsoft reference pages](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/main/styleguide/developer-content/reference-documentation.md) | Describe an element without repeating its name; give type, required or optional, and default for a parameter; list exceptions with their conditions | [yes] in tables |
| [PEP 257](https://github.com/python/peps/blob/02d07ca846c48e8fe87ac640a2795410ec672d9e/pep-0257.txt) | Summary on one line, as a command ("Return that"), ending in a period, not a restated signature. Document arguments, return value, side effects, exceptions, restrictions. | [yes] |
| [numpydoc](https://github.com/numpy/numpydoc/blob/7ea993a6177b5b2186cd1bd96b83ee19d2bd641a/doc/format.rst) | Fixed section order; type and description for every parameter; default stated; fixed values in braces | [yes], [already a linter](https://github.com/numpy/numpydoc/blob/7ea993a6177b5b2186cd1bd96b83ee19d2bd641a/numpydoc/validate.py): GL07 order, SS03 period, SS05 verb form, PR04 and PR07 parameters, RT03, EX01 examples |
| [RFC 505](https://github.com/rust-lang/rfcs/blob/8d5464536b47165c6ddc2d51e5667a482b5c164a/text/0505-api-comment-conventions.md), [RFC 1574](https://github.com/rust-lang/rfcs/blob/8d5464536b47165c6ddc2d51e5667a482b5c164a/text/1574-more-api-documentation-conventions.md) | Summary on one line in the third person ("Returns"); headings Examples, Panics, Errors, Safety; link the types | [yes] |
| [Rust API guidelines](https://github.com/rust-lang/api-guidelines/blob/8486acc2b2fe856f3ffabb6736e28d18656f1943/src/documentation.md) | Sections for errors, panics and safety where they apply | [hint] |
| [Go doc comments](https://github.com/golang/website/blob/05f06604c6df29052082c6f653ebb1a92666a06b/_content/doc/comment.md) (June 2022) | A full sentence that starts with the declared name; say what it returns or does; special cases, zero value, concurrency; no implementation details | first word [yes], rest [no] |

#### Manual pages

- [OpenBSD mdoc(7)](https://github.com/openbsd/src/blob/443e243ab62e669ede10a472df1fb12e735ce2d9/share/man/man7/mdoc.7): fixed section order from NAME to BUGS; a one-line description; options in alphabetical order; SEE ALSO sorted by section, then by name; "Make sure that examples work properly!" [yes] apart from the last
- [Linux man-pages(7)](https://github.com/mkerrisk/man-pages/blob/ae6b221882ce71ba82fcdbe02419a225111502f0/man7/man-pages.7): the same kind of order; one entry per error condition, alphabetical; mark the version of a new flag; leave out internals; new line at each sentence and clause. [yes] apart from internals
- [FreeBSD primer, manual pages](https://github.com/freebsd/freebsd-doc/blob/6daad0b76d5ecfef4b50027fcd9826362fc5d867/documentation/content/en/books/fdp-primer/manual-pages/_index.adoc) and [writing style](https://github.com/freebsd/freebsd-doc/blob/6daad0b76d5ecfef4b50027fcd9826362fc5d867/documentation/content/en/books/fdp-primer/writing-style/_index.adoc): commands, not "you should"; no weak words such as "should", "might", "try", "could"; one sentence per line. [yes]

#### Order of information in a manual

- "at each point, address the most fundamental and important issue raised by the preceding text." [GNU standards](https://github.com/coreutils/gnulib/blob/0ad3ea4951f77835d02180021589f3a849d885f2/doc/standards.texi) [no]
- Order a manual by the questions a user has, not by the structure of the program. This holds "at every level, from the lowest (ordering sentences in a paragraph) to the highest". [GNU standards](https://github.com/coreutils/gnulib/blob/0ad3ea4951f77835d02180021589f3a849d885f2/doc/standards.texi) [no]
- After the title come one to three sentences that say what this is and why somebody would use it. [Google Markdown guide](https://github.com/google/styleguide/blob/54aad34238e976293a6fe1a52ac72abd61dc9f6f/docguide/style.md) [yes] for length and position
- The opening paragraph summarises the page and stands before the first heading. [MDN](https://github.com/mdn/content/blob/3c7952277be68c0dafa53b18f535adb33a435181/files/en-us/mdn/writing_guidelines/writing_style_guide/index.md) [yes]
- The Syntax section comes right after the introduction and shows every call form on its own line. [MDN](https://github.com/mdn/content/blob/3c7952277be68c0dafa53b18f535adb33a435181/files/en-us/mdn/writing_guidelines/page_structures/syntax_sections/index.md) [yes] on typed pages

### Inferences

- Contradictions that make a rule a house choice, not a default: summary line in the third person (Rust, Go) or as a command (PEP 257, numpydoc); "you" (Microsoft, Kubernetes) or no "you" (FreeBSD); task title as bare verb, -ing form or "How to"; an abstract that starts "This document…" (common in RFCs) against bans on self-reference (GitLab, Red Hat); introduction before a list of prerequisites (Google) or none (Red Hat).
- What reference rules share: name repeated as description, missing default, missing type and missing examples can all be read from a table or a definition list. numpydoc shows that such a check works for docstrings; nothing like it was found for Markdown tables.

### Gaps

- The Google and Apple pages were blocked, so Google is quoted from search excerpts. For [Apple, SR](https://help.apple.com/pdf/applestyleguide/en_US/apple-style-guide.pdf) only one rule was confirmed: spell out unfamiliar abbreviations at first occurrence.
- The list of messages of `mandoc -T lint` was not read. It is a working linter for the order and form of manual pages and worth a look.
- No guide gives data for its reasons. "Readers copy code" and "users scan" are stated, not proven, in the pages read.

## 3. What do structured approaches prescribe, and on what evidence?

### Takeaway

DITA has the most checkable rules, because it fixes the parts of a topic and their order. Diátaxis and minimalism mainly say what does not belong on a page. The evidence is strongest for warnings before instructions and for error information, and contested for Information Mapping.

### Cited Findings

- **DITA 1.3, task**: strict order of prerequisites, context, steps, result, troubleshooting, example, follow-up. [DITA task topic](https://github.com/oasis-tcs/dita/blob/d19bfdf21055055752662a044dc8e1860ae1cfc2/specification/archSpec/technicalContent/dita-task-topic.dita) [yes] on typed pages
- **DITA 1.3, step**: each step has one command, which "should not be more than one sentence"; explanation follows it in a separate element. [cmd](https://github.com/oasis-tcs/dita/blob/d19bfdf21055055752662a044dc8e1860ae1cfc2/specification/langRef/technicalContent/cmd.dita) [yes]
- **DITA 1.3, short description**: one paragraph with "one or two sentences of no more than 50 words"; it also serves as link preview and search result. [shortdesc](https://github.com/oasis-tcs/dita/blob/d19bfdf21055055752662a044dc8e1860ae1cfc2/specification/langRef/base/shortdesc.dita) [yes]
- **Diátaxis**: four kinds of pages. Reference only describes and is "austere and to the point". [Reference](https://github.com/evildmp/diataxis-documentation-framework/blob/a15ee44c379f5741969379f4a8bb1a4f1295e2ed/reference.rst). A how-to guide has only actions, links to explanations, and uses conditional commands: "If you want x, do y. To achieve w, do z." [How-to guides](https://github.com/evildmp/diataxis-documentation-framework/blob/a15ee44c379f5741969379f4a8bb1a4f1295e2ed/how-to-guides.rst) The pages read cite no evidence. [hint]
- **Information Mapping** (Horn): break text into small labelled chunks, one kind of information per chunk, consistent labels. [Overview](https://en.wikipedia.org/wiki/Structured_writing). [hint]
- Its evidence is disputed. Experiments by Le Pair and others found no support for claims of Horn in the first experiment, and say that such claims are seldom tested. [Information Design Journal 15(1), 2007, SR](http://cjpublications.nl/2007_LePair_Jansen_Korzilius_VanGerdingen_DeGraaf_Visser.pdf); [Jansen and others 2003, SR](https://www.jbe-platform.com/content/journals/10.1075/dd.4.1.05jan)
- **Minimalism**: choose an action-oriented approach, give the reader a chance to act at once, support the recognition and repair of errors. [van der Meij & Carroll 1995, SR](https://eric.ed.gov/?id=EJ504916); the other principles were not confirmed. [no], apart from the presence of error information
- Error information in a manual helped readers find errors faster and correct them better. Study by Lazonder & van der Meij, known only as cited in [van der Meij & Carroll 1995, SR](https://eric.ed.gov/?id=EJ504916)
- **Order of condition and action**: sentences were read faster when the action came first. [Dixon 1982, SR](https://www.sciencedirect.com/science/article/abs/pii/S002253718290456X). This speaks against a strict condition-first rule if reading speed is the goal. Another study by Dixon found faster reading when the information on the overall structure came first. [Dixon 1987, SR](https://www.sciencedirect.com/science/article/abs/pii/0749596X8790060X)
- **Position of warnings**: more people complied when the warning stood before the instructions than after them. [Wogalter and others 1987, SR](https://safetyhumanfactors.kazumya.com/wp-content/uploads/2022/09/8WogalterGodfreyFontenelleDesaulniersRothsteinLaughery1987.pdf)
- **Examples**: specific instructions and examples help at the first attempt; more general ones help learning and transfer. [Eiriksdottir & Catrambone 2011, SR](https://journals.sagepub.com/doi/abs/10.1177/0018720811419154)

### Inferences

- Condition first is a rule for safety, not for speed: it protects a reader who acts while reading. That fits a check on steps, not on descriptive sentences.
- A page can only be checked against a type if the type is known. A linter needs a declared type (front matter, folder) or must recognise it by its parts, for example an ordered list of commands or a parameter table.

### Gaps

- Article texts behind paywalls (Dixon, Wogalter, Lazonder, Le Pair, van der Meij) were not read. Effect sizes seen in secondary sources are left out.
- The original of Horn's method (1969, 1989) was not available.

## 4. Where do independent sources agree, and which rules concern the document?

### Takeaway

Twelve rules have support from three or more independent sources, and nearly all concern structure or order instead of words. In real pre-2023 documentation most violations are rare, on 1 to 8% of pages, so a check on them would be quiet; but only some of the hits I read were real defects.

### Cited Findings

#### Agreement

| Rule | Sources | Kind |
| --- | --- | --- |
| Expand an abbreviation at first use | RFC 7322 §3.6, W3C, MDN, FreeBSD, Microsoft, Apple [SR] | order |
| One action per step | STE 5.2, DITA `cmd`, Red Hat, Microsoft | sentence and list |
| Steps are commands | STE 5.3, DITA, Microsoft, FreeBSD, GitLab | sentence |
| The warning comes before the action | STE 7, MIL-STD-38784, IEC/IEEE 82079-1, Wogalter | order |
| No instructions in notes; few notes | STE 5.5, MIL-STD-38784, Red Hat, GitLab | structure |
| Prerequisites before steps | DITA, Red Hat, Kubernetes, DigitalOcean | order |
| Text around every code sample | Google [SR], MDN, DigitalOcean, Microsoft | structure |
| Every item in a reference has an example | Rust, numpydoc, GitLab REST, MDN, GNU, FreeBSD | document |
| A short summary first, which can stand alone | DITA, RFC 7322 §4.3, PEP 257, Rust, MDN, Google | order |
| A single step is not numbered | Microsoft, Red Hat, Google [SR], DITA | structure |
| Reserved names in examples | RFC 7322 §3.3, W3C, GitLab, Red Hat | code |
| Fixed section order per page type | RFC 7322 §4, mdoc, man-pages, numpydoc, DITA | document |

Links to these sources are in sections 1 to 3.

#### How often good documentation breaks these rules

Own count. The corpus has 1,625 Markdown pages with at least 150 words: [Kubernetes tasks and concepts](https://github.com/kubernetes/website/tree/8eb33afd12b1820c90a19c27d7a059006285c7e9/content/en/docs) (282), [GitLab user, CI and administration pages](https://github.com/gitlabhq/gitlabhq/tree/v15.6.0/doc) (677), [MDN Learn](https://github.com/mdn/content/tree/3c7952277be68c0dafa53b18f535adb33a435181/files/en-us/learn) (367), [the Rust book](https://github.com/rust-lang/book/tree/72b2348d78082d6a09a666a64578655efbdc17c3/src) (96) and [Everything curl](https://github.com/curl/everything-curl/tree/04586cf2a1572307e7dbf5f7f48292ace1017237) (203). All but Kubernetes are from November 2022. The script parses Markdown and uses simple patterns; a step counts as a command if its first word is in a list of about 110 verbs. "Pages" = share of pages with at least one hit. "Right" = my own reading of a random sample against the rule; one reader, small samples, lines read without the full page around them.

| Pattern | Hits | Out of | Pages | Right in the sample |
| --- | --- | --- | --- | --- |
| Two admonitions in a row | 160 | 2,817 admonitions | 7.4% | 12 of 12 |
| Acronym introduced, then never used again in the text | 142 | 427 introductions | 7.2% | not judged |
| Acronym used before its expansion | 69 | 427 introductions | 3.1% | not judged; at least 1 of 20 wrong |
| Placeholder never explained nearby | 236 | 457 code blocks with placeholders | 6.8% | low: most names explain themselves |
| Step with two or more command sentences | 94 | 7,171 steps | 3.3% | more than half |
| Step with ", then" and a second command | 35 | 7,171 steps | 1.7% | 20 of 20, but mostly two clicks in one place, which Microsoft allows |
| Sentence over 20 words in a step | 368 | 7,171 steps | 10.4% | mechanical |
| Procedure with more than 7 steps | 95 | 1,527 procedures | 4.5% | mechanical |
| Procedure with more than 9 steps | 34 | 1,527 procedures | 1.8% | mechanical |
| Ordered list with one item | 54 | 3,074 ordered lists | 1.9% | 12 of 12 |
| Note that starts with a command | 30 | 2,096 notes | 1.5% | 15 of 20 |
| Note with "must", "need to", "make sure" | 187 | 2,096 notes | 8.4% | about 12 of 20 |
| Warning directly after a code block | 30 | 506 warnings | 1.7% | about 9 of 20 |
| Warning inside a step, after its text | 8 | 506 warnings | 0.4% | about 4 of 8 |
| One-sentence warning without a consequence | 54 | 506 warnings | 3.0% | about 12 of 20 |
| Command first, then "if" or "unless" with a clause | 25 | 7,171 steps | 1.2% | 15 of 20 |
| Whole step marked optional only at its end or middle | 27 | 7,171 steps | 1.5% | 7 of 20; the others are optional parts of a step |
| Empty table cell | 67 tables | 596 tables | 2.9% | 11 of 12 |
| Description that only repeats the name | 48 | not counted | 0.7% | 15 of 20 |
| Code block directly after a heading | 225 | 11,660 code blocks | 4.1% | about 4 of 12; the heading often says enough |
| Code block directly after a code block | 496 | 11,660 code blocks | 7.4% | low: command and output, or HTML and CSS |
| List directly after a heading, usual headings excepted | 565 | 11,012 lists | 15.3% | low: GitLab and Red Hat want this for steps |
| Some list items end in a period, others not | 351 | 4,659 simple lists | 17.0% | about 13 of 20 |
| Sub-heading contains the whole page title | 75 | not counted | 2.8% | 5 of 20 repeat it exactly |
| Text ends in a colon, then a heading of the same or a higher level | 5 | 17,175 such lead-ins | 0.3% | 5 of 5 |
| Command in a list of prerequisites | 7 | 63 items | 0.3% | 7 of 7 |
| Invented example domain (`foo.com`, `mydomain.io`) in code | 9 pages | – | 0.6% | 9 of 9 |
| Sentence that starts with "Except" | 1 | 126,228 sentences | 0.1% | 0 of 1 |
| RFC 2119 words in capitals without a citation | 0 | – | 0% | – |

- A real case for the rule on warnings: [the Kubernetes page on namespaces](https://github.com/kubernetes/website/blob/8eb33afd12b1820c90a19c27d7a059006285c7e9/content/en/docs/tasks/administer-cluster/namespaces.md) shows `kubectl delete namespaces …` and only then warns that "This deletes _everything_ under the namespace!"
- A real case for the rule on notes: a note in the GitLab documentation tells the reader to replace two placeholders in the code. [Container registry with Geo](https://github.com/gitlabhq/gitlabhq/blob/v15.6.0/doc/administration/geo/replication/container_registry.md) A reader who skips notes copies a broken configuration.
- GitLab breaks its own ban on neighbouring alert boxes 64 times in 677 pages. The written rule alone did not prevent it.

### Inferences

- Low rates on good pages are what a default rule needs. Precision is the open problem: for the rules that need to know whether a sentence is a command, about three in four hits were right (note with a command, condition after a command). That is enough for a hint, not for an error.
- The structural rules (admonitions in a row, one-item list, empty cell, dangling colon, invented domain) need no language knowledge and were almost always right.
- Rules to drop as defaults: list directly after a heading, code after code, "Except" at the start, limits on abbreviations per document, sentence starts with a numeral. They fire on normal text or never.
- Rules about the document (presence of an example, section order, prerequisites before steps, summary first) need the page type. They fit an optional rule set per type and not the default.

### Gaps

- The sample has no weak or machine-written documentation, so these numbers show false alarms and not whether a rule separates good from bad pages.
- Recall was not measured. The verb list misses commands with other verbs.
- The counting script was a throwaway and is not in the repository. Before a rule goes into the linter, count it again with the linter's own parser.
- "Right" means that the text breaks the rule as the sources state it. It does not show that readers are harmed.

## Candidate rules for a linter

New against the earlier note, unless marked. Order: most promising first within each group. "Default" is my recommendation.

### Steps, notes and warnings

| # | Rule | Source with section | Match in Markdown | Expected false alarms | Default |
| --- | --- | --- | --- | --- | --- |
| 1 | No instruction in a note | STE 5.5; MIL-STD-38784; Red Hat structure | Note or tip whose first sentence starts with a command verb, or contains "must", "need to", "make sure" | Tips ("Use X to…"), "See …", feature conditions; 1 in 4 for the verb form, more for "must" | hint, verb form only |
| 2 | No two admonitions in a row | GitLab "Alert boxes"; Red Hat; MIL-STD order | Two sibling admonitions without text between | Pages that open with a feature flag and a warning | yes |
| 3 | The warning comes before the action | STE 7; MIL-STD-38784; IEC/IEEE 82079-1 | Warning or caution directly after a code block or as a later child of a step | Warnings on the result or on another topic; about half | hint |
| 4 | A warning names the consequence | STE 7.3; MIL-STD-38784; Red Hat | One-sentence warning without "can", "will", "lose", "delete", "because" and similar | Consequence said in other words; 2 in 5 | hint |
| 5 | One action per step | STE 5.2; DITA `cmd`; Red Hat; Microsoft | Item in an ordered list with two sentences that start with command verbs, or ", then" and a command verb | Two clicks in one place; "Use X for guidance"; "Wait, then …" | hint |
| 6 | Condition before the command | STE 5.4; Google highlights | Step that starts with a command verb and has "if" or "unless" with a subject after it | Interface labels with "if"; conditions on a side remark; 1 in 4. Not outside steps (plainlanguage.gov, Dixon 1982) | hint |
| 7 | Mark an optional step at its start | GitLab; Google procedures | "(optional)" or "optionally" after the first word of a step | Steps with an optional part: two thirds, unless limited to a mark at the end | hint, end mark only |
| 8 | A single step is not numbered | Microsoft; Red Hat; Google; DITA `steps` | Ordered list with one item | Lists broken by text that is not indented: also a defect | yes |
| 9 | Prerequisites are states, not commands | Red Hat structure | List item under "Prerequisites" or "Before you begin" that starts with a command verb | Few; Google and others write commands here | optional |
| 10 | Reason first in a step | GitLab | Step that ends in "so that…" or "for the changes to take effect" | Results that the reader should expect | optional |
| 11 | Short steps | STE 5.1 | Step sentence over 20 words, counted as in STE 8.4 to 8.7 | Paths and names, if counted as many words | optional |

### Code, lists, tables

| # | Rule | Source with section | Match in Markdown | Expected false alarms | Default |
| --- | --- | --- | --- | --- | --- |
| 12 | A colon leads to something | Google lists and code samples; Microsoft lists | Paragraph that ends in a colon and is followed by a heading of the same or a higher level, or by the end of the file | Almost none | yes |
| 13 | No empty table cells | Microsoft tables; GitLab | Empty body cell, except in the top left corner | Spanned rows, matrices with marks | yes |
| 14 | Explain placeholders | Google placeholders; Red Hat; GitLab | `<name>` or `YOUR_NAME` in a code block, with no mention of the name in the next blocks | Names that explain themselves; half of all blocks | optional, one report per page |
| 15 | Introduce every code block | Google code samples; MDN; DigitalOcean; Microsoft | Code block directly after a heading, with no text after it either | Headings that say what the command does: two thirds | optional |
| 16 | Command and output apart | Kubernetes; DigitalOcean | Block with `$` lines and other lines | Sessions shown on purpose (the Rust book) | optional |
| 17 | Reserved names in examples | RFC 7322 §3.3; W3C; GitLab | Invented domain with a real ending in a code block or text | Few; real companies need a list | yes |
| 18 | List items have one form | Microsoft lists; GitLab; STE 4.3 | Some items end in a period, others not | Link lists with question marks; long items with several sentences | optional |
| 19 | No table inside a step | Google tables | Table as a child of an ordered item | Value tables for forms | optional |
| 20 | A sublevel has at least two items; at most 4 levels | MIL-STD-38784 | Nested list with one item; depth over 4 | A single remark under an item | hint for depth |
| 21 | Omitted code is a comment | Google code samples | Line with only `...` in a code block | Languages where `...` is code (Python, Go) | no |

### Terms, references, reference entries

| # | Rule | Source with section | Match in Markdown | Expected false alarms | Default |
| --- | --- | --- | --- | --- | --- |
| 22 | Do not introduce an acronym that is not used again | Microsoft acronyms | "Long Form (LF)" and no further "LF" in text, code or headings | Acronyms that readers know better than the long form, or search for | hint |
| 23 | Expand before use, and only once | RFC 7322 §3.6; W3C; MDN; Apple | "LF" in the text before "Long Form (LF)"; a second expansion | Repetition for readers who jump to a section | hint. The earlier note has "at first use"; order and repetition are new |
| 24 | A description says more than the name | Microsoft reference; PEP 257; numpydoc PR07 | Table row or definition whose last cell has only words from the name in the first cell | Mapping tables; names that need no description; 1 in 4 | hint |
| 25 | Quantity with a unit, option with a default | Default: numpydoc, PEP 257, Microsoft reference. Unit: no source found, own idea | Option named "timeout", "size", "interval" without a unit in the row | Unit given above the table; counts | optional |
| 26 | Capitalised key words need a source | RFC 7322 §4.8.2; RFC 8174 §2; W3C | MUST, SHOULD, SHALL in capitals twice or more, no RFC 2119 or BCP 14 in the file; or capitals and lower case mixed in a file that cites it | Shouted "MUST"; SQL | yes, for specifications |
| 27 | No key words in examples and notes | W3C Manual of Style | The same words inside a note or under "Example" | Quoted text | optional |
| 28 | Every reference is cited | RFC 7322 §3.5 | Defined link or footnote without use, and the reverse | None | yes, if not covered by the link rules |
| 29 | Sub-heading does not repeat the page title | GitLab topic types | Sub-heading equal to the title | Titles of one word | yes for equal, no for contained |
| 30 | No bad example | FreeBSD primer | "never do this", "not recommended in production" right after a code block | Security notes that are needed | hint |

### Whole page, only with a known page type

| # | Rule | Source with section | Match in Markdown | Expected false alarms | Default |
| --- | --- | --- | --- | --- | --- |
| 31 | Summary first, able to stand alone | DITA `shortdesc`; RFC 7322 §4.3; Google Markdown guide; MDN | First block after the title: a paragraph with at most 2 to 3 sentences and 50 words, no "see above", no citation | Tutorials with a longer opening | optional; extends no. 38 of the earlier note |
| 32 | Prerequisites before steps, verification after | DITA task; Red Hat modular docs | Heading "Prerequisites" after an ordered list of commands | Pages with several procedures | per type |
| 33 | An example on every reference page | Rust RFC 1574; numpydoc EX01; GitLab REST; FreeBSD | Page of type reference without a code block or without "Example" | Glossaries, limits, tables of codes | per type |
| 34 | Fixed section order | mdoc(7); man-pages(7); numpydoc GL07; RFC 7322 §4 | Known section names in the wrong order | Own templates | per type, order given in the configuration |
| 35 | Troubleshooting: message, cause, remedy | GitLab troubleshooting; Red Hat; minimalism | Entry under "Troubleshooting" without a second sentence, command or link | Known problems without a remedy | per type |
| 36 | A page has content of its own | GitLab topic types; plainlanguage.gov cross-references | Page where nearly all blocks are links | Index pages | per type |

Rejected after counting: list directly after a heading, code block after a code block, "Except" at the start of a sentence, numeral at the start of a sentence, at most three abbreviations per document.
