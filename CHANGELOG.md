# Changelog

All notable changes to this project are documented here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/).

## [0.1.0] - 2026-12-01

First public release.

### Added
- `normalize()` with opt-in switches for alef forms, ya, ta marbuta, digits, punctuation, repeated characters and diacritics, plus the `strip_diacritics()`, `to_ascii_digits()` and `squeeze_repeats()` helpers.
- `arabizi_to_arabic()` and `is_arabizi()`: rule based Arabizi (Latin chat Arabic) conversion with a lexicon of common Egyptian, Levantine and Gulf words.
- `DialectClassifier`, a multinomial Naive Bayes baseline over word and character n-grams for MSA, Egyptian, Gulf, Levantine and Maghrebi Arabic, trainable on your own data and serializable to JSON.
- A small original seed corpus (`shamy_arabic/_corpus.py`) and tests for every public function.

[0.1.0]: https://github.com/omarelshamyx-dotcom/shamy-arabic-nlp/releases/tag/v0.1.0
