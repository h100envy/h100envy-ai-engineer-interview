# Retrieval in more than one language

**Medium** · retrieval · [Practice online](https://aileak.zip/practice/multi-retrieve)

Users ask in several languages. The documents are mostly in two of those languages. Design retrieval so a question in language A can find a document in language B when that is the right document.

- No single correct diagram.
- A good answer names the data, the model, the eval, and the failure mode.

<details><summary>Hints</summary>

- What fails if you only test questions and pages in the same language?
- When would you translate the query?
- What does the user see from the other-language page?

</details>

<details><summary>Reference answer</summary>

Embed questions and documents with one multilingual embedding model, and check on a small bilingual set that a translated question lands near the original document. Also keep a lexical index per language, because names and SKUs still matter. A query in language A is embedded as-is. You may additionally translate it to language B and search both, then merge by score, if the embedding model is weak on that pair. Measure that. Do not assume it.

Answer in the user's language even when the source chunk is in another. The citation shows the original text and the language. Eval is a set of questions whose supporting page is in the other language, and you report recall on that set separately from same-language recall. Same-language recall can look fine while cross-language recall is zero.

#### Review criteria

- One multilingual embedding, checked on a bilingual set.
- Lexical search stays for names and codes.
- Optional translation is measured, not assumed.
- The answer language follows the user.
- Cross-language recall is its own number.

</details>
