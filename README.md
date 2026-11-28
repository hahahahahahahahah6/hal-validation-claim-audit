# HAL identifier claim audit

An offline static auditor of documented HAL-identifier claims in Python repositories. It compares README and documentation prose with recognized calls in source code, without executing repository code.

## Usage

```sh
python3 -m pip install .
hal-validation-claim-audit audit .
python3 -m hal_validation_claim_audit audit . --json
hal-validation-claim-audit --version
```

The audit accepts one optional repository path. Use `--ignore PREFIX` repeatedly to omit path prefixes, `--verbose` for counts, and `--fail-on medium` to include test-only findings in the failure threshold. The default threshold is high. Exit status is 0 for a pass, 2 for a finding at the threshold, and 1 for a usage or I/O error.

The finding identifiers are:

```
documented-hal-validation-claim-false
documented-no-hal-validation-claim-false
```

Positive claims without production evidence are high severity, or medium when evidence appears only in tests. Negative claims contradicted by production evidence are high severity. Fenced documentation is excluded, while inline code counts. Python files are parsed statically; symlinks and production evidence in fixtures, docs, and examples are excluded.

## Matched phrases

```
validate hal
validates hal
validating hal
hal validation
hal validations
hal validator
hal validation check
hal check
check hal
verify hal
hal verification
hal is valid
hal is invalid
valid hal
invalid hal
hal validity
hal format validation
validate hal format
hal length validation
hal character validation
is valid hal
is hal valid
hal validation library
hal validation function
hal validation tool
checks hal
checking hal
verifies hal
verifying hal
validate hal id
validates hal id
validating hal id
hal id validation
hal id validations
hal id validator
hal id validation check
hal id check
check hal id
verify hal id
hal id verification
hal id is valid
hal id is invalid
valid hal id
invalid hal id
hal id validity
hal id format validation
validate hal id format
is valid hal id
is hal id valid
hal id validation library
no hal validation
does not validate hal
no hal validator
no hal validation check
does not support hal validation
without hal validation
hal validation not supported
hal validation not available
cannot validate hal
cannot check hal
does not check hal
no hal check
does not verify hal
no hal verification
hal validation not implemented
does not validate hal format
no hal id validation
does not validate hal id
no hal id validator
hal id validation not supported
cannot validate hal id
does not verify hal id
no hal id verification
hal id validation not implemented
```

```
hal
hal id
hal.science
hal:
identifier
digits
prefix
suffix
```

## Phrase hazards

```
validate hal
```

The bare phrase above can describe a manual runbook step.

```
hal validation
```

The bare phrase above can describe a roadmap feature.

```
hal validator
```

The bare phrase above can describe a hosted web page.

```
hal check
```

The bare phrase above can describe a field-presence lint rule.

```
check hal
```

The bare phrase above can describe a manual runbook step.

```
verify hal
```

The bare phrase above can describe a visual account confirmation.

```
hal validation check
```

The bare phrase above can describe a field-presence check.

```
valid hal
```

The bare phrase above can appear as example output.

```
hal is valid
```

The bare phrase above can appear as example error text.

```
hal is invalid
```

The bare phrase above can name a configuration flag or column.

```
hal validity
```

The bare phrase above can describe a format without code.

```
hal format validation
```

The bare phrase above can describe a shape-only check.

```
validate hal format
```

The bare phrase above can name a specification section.

```
validate hal id
```

The bare phrase above can describe a manual runbook step.

```
hal id validation
```

The bare phrase above can describe a manual runbook step.

```
check hal id
```

The bare phrase above can describe a manual runbook step.

```
verify hal id
```

The bare phrase above can name a specification section.

```
hal id check
```

The bare phrase above can name a reference-data checklist item.

```
hal id validation check
```

The bare phrase above can describe a result from an external platform.

```
hal id validator
```

The bare phrase above alone names a string without judging it.

```
hal
```

The bare phrase above alone does not claim a judgement.

```
hal id
```

The bare phrase above alone does not claim a judgement.

```
hal.science
```

The bare phrase above alone does not claim a judgement.

```
hal:
```

The bare phrase above alone does not claim a judgement.

```
identifier
```

The bare phrase above alone does not claim a judgement.

```
digits
```

The bare phrase above alone does not claim a judgement.

```
prefix
```

The bare phrase above alone does not claim a judgement.

```
suffix
```

The bare phrase above alone does not claim a judgement.

## Limitations

A conversion call builds a resolver address and never judges a string.

A network fetch asks a service for a record and never judges a string.

A direct pattern match is a shape check, not a library judgement.

A Handle call judges a wider namespace and is not recognised.

A DOI call judges a digital object identifier string and is not recognised.

An arXiv call judges a preprint identifier string and is not recognised.

A PMID call judges a bare integer string and is not recognised.

A VIAF call judges a virtual authority file identifier string and is not recognised.

The validators package does not provide the relevant route.

The stdnum package does not provide the relevant route.

Strings, comments, imports and bare references do not establish a call.

Syntax errors prevent source evidence.

Calls split across modules do not combine into evidence.

A subprocess invocation does not count.

Roadmap, changelog and TODO prose can produce claims without implemented code.

The library does not establish registration of any string.

There is no check digit, so any eight digits pass the shape check.

A prefixed form is accepted: hal:hal-01234567 is accepted.

An uppercase prefix is accepted: HAL:hal-01234567 is accepted.

An uppercase body is rejected: HAL-01234567 is rejected.

A trailing space fails the shape check.

A trailing newline passes the shape check.

A leading space fails the shape check.

A resolver address is rejected: https://hal.science/hal-01234567 is rejected.

An empty string fails the shape check.

A single-character slip in the digits still passes the shape check.

A conversion call never judges: to_url returns an address for garbage.

A normalizing call never judges: normalize_hal returns garbage unchanged.

Seven digits fail the shape check: hal-0123456 is rejected.

Nine digits fail the shape check: hal-012345678 is rejected.

A version suffix without digits fails: hal-01234567v is rejected.

A version suffix with digits is accepted: hal-01234567v2 is accepted.

A two-letter prefix fails the shape check: ab-01234567 is rejected.

Any three-letter prefix passes the shape check: abc-01234567 is accepted.

An underscore prefix form is accepted: sic_01234567 is accepted.

A hyphen form of a memory prefix is accepted: mem-01234567 is accepted.

Non-string input raises an error instead of judging.

A detection call on a bare identifier returns hal.

A detection call on a resolver address returns url only.

A normalizing call lowercases and strips a prefix instead of judging it.

The dollar anchor matches before a trailing newline, so a trailing newline passes the shape check.

A letter in the digits fails: hal-0123456a is rejected.

A trailing letter fails: hal-01234567x is rejected.

The predicate returns a match object or None and uses a generic lowercase prefix of three or more letters, so lookalike prefixes also pass.

The underscore branch accepts only sic, mem and ijn.

The source scan is heuristic and cannot establish runtime behavior.

## Differentiation

Fetching a HAL record over the network (the record-lookup family).

Reading a HAL ID out of text or a document (the extraction family).

Checking whether a string is a well-formed digital object identifier string (the doi family).

Checking whether a string is a well-formed handle-system string (the handle family).

Checking whether a string is a well-formed uniform resource name (the urn family).

Checking whether a string is a well-formed archival resource key (the ark family).

Checking whether a string is a well-formed preprint identifier string (the arxiv family).

Checking whether a string is a well-formed bare decimal integer string (the pmid family).

Checking whether a string is a well-formed PubMed Central ID string (the pmcid family).

Checking whether a string is a well-formed researcher identifier string (the orcid family).

Checking whether a serial number passes the ISSN check digit (the issn family).

Checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family).

Checking whether a URL is well-formed (the url family).

Checking whether a string is a well-formed ror string (the ror family).

Checking whether a string is a well-formed virtual authority file identifier string (the viaf family).

Checking whether a string is a well-formed wikidata identifier string (the wikidata family).

Checking whether a string is a well-formed integrated authority file identifier string (the gnd family).

Checking whether a string is a well-formed software-heritage string (the swh family).

Checking whether a string is a well-formed openalex identifier string (the openalex family).

Checking whether a string is a well-formed name identifier string (the isni family).

Checking whether a library identifier string is well-formed (the isil family).

Checking whether a string is a well-formed text-content string (the istc family).

Checking whether a string is a well-formed science-resource string (the cstr family).

Checking whether a string is a well-formed research-resource string (the rrid family).

Checking whether a barcode number string is well-formed (the ean family).

Checking whether a barcode number string is well-formed (the gtin family).

Checking whether a card number is well-formed (the credit-card family).

Checking whether an email address is well-formed (the email family).

Checking whether a phone number is well-formed (the phone family).

Checking whether a universally unique identifier string is well-formed (the uuid family).

Checking whether a string is a well-formed six-letter classification string (the cfi family).

Checking whether a creditor-reference string is well-formed (the creditor-reference family).

Reading a classification string out of a document (the classification-code-extraction family).

Looking a string up by its classification code (the classification-code-lookup family).

Assigning a new classification code to a string (the classification-code-assignment family).

Checking whether input is checked at all (the generic validation family).

Checking whether a bank account number passes the IBAN check digit (the IBAN-validation family).

Checking whether a version string is a well-formed semantic version (the semver-validation family).

Checking whether a hardware address string is well-formed (the MAC-address-validation family).

Checking whether a business identifier code string is well-formed (the BIC-validation family).

Checking whether a cron-expression string is well-formed (the cron-expression-validation family).

Turning a cron-expression string into a human-readable sentence (the cron-expression-description family).

Checking whether anything runs on a schedule (the scheduled-execution family).

Checking whether a date string is well-formed (the date-validation family).

Checking whether a call times out (the timeout family).

Checking whether a payment is processed (the payment-processing family).

Reading a card number out of a document (the credit-card-extraction family).

Checking whether a user is authenticated (the auth family).

Hashing a password (the password-hashing family).

Generating a password (the password-generation family).

Encrypting a PDF (the PDF-encryption family).

Sending an email (the email-sending family).

Sending a text message (the SMS-sending family).

Reading data out of a document (the document-extraction family).

Scanning a barcode (the barcode-scanning family).

Checking whether a password is strong (the password-strength family).

Checking whether a document matches a JSON Schema (the JSON-Schema-validation family).

Checking whether a domain name is well-formed (the domain-validation family).

Checking whether an IP address is well-formed (the IP-validation family).

Parsing JSON (the JSON-parsing family).

Matching a regular expression (the regex family).

Parsing a URL (the URL-parsing family).

Fetching a URL (the URL-fetching family).

Resolving a domain name (the DNS family).

Generating a barcode (the barcode-generation family).

Reading an account number out of a document (the account-extraction family).

Reading a vehicle identification number out of a document (the VIN-extraction family).

Decoding a vehicle identification number (the VIN-decoding family).

Looking up a vehicle identification number's history (the VIN-history-lookup family).

Checking whether a hex color string is well-formed (the hex-color-validation family).

Checking whether a chemical registry number string is well-formed (the CASRN-validation family).

Checking whether a stock-exchange identifier string is well-formed (the SEDOL-validation family).

Checking whether a securities identifier string is well-formed (the ISIN-validation family).

Looking up a securities identifier's record (the ISIN-record-query family).

Reading a securities identifier out of a document (the ISIN-extraction family).

Checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a HAL ID).

Checking whether a device identifier string is well-formed (the IMEI-validation family).

Checking whether a mobile equipment identifier string is well-formed (the MEID-validation family).

Checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family).

Checking whether a music number string is well-formed (the ISMN-validation family).

Checking whether an audiovisual number string is well-formed (the ISAN-validation family).

Checking whether a release identifier string is well-formed (the GRid-validation family).

Checking whether a serial number string is well-formed (the generic-serial-number family).

Checking whether a financial instrument identifier string is well-formed (the FIGI-validation family).

Looking up a financial instrument identifier's record (the FIGI-record-query family).

Reading a financial instrument identifier out of a document (the FIGI-extraction family).

Checking whether a recording code string is well-formed (the ISRC-validation family).

Checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family).

Checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family).

Checking whether a Tron address string is well-formed (the Tron-address-validation family).

Checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family).

Checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family).

Checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family).

Checking whether a transaction hash string is well-formed (the transaction-hash-validation family).

Checking whether a private key string is well-formed (the private-key-validation family).

Looking up a balance or transactions on a block explorer (the block-explorer family).

Generating an address (the address-generation family).

Reading an address out of a document (the address-extraction family).

Confirming receipt of a payment (the payment-receipt family).

Reading a spreadsheet (the spreadsheet-reading family).

Generating a spreadsheet (the spreadsheet-generation family).

Reading a Word document (the Word-reading family).

Generating a Word document (the Word-generation family).

Reading a presentation (the presentation-reading family).

Generating a presentation (the presentation-generation family).

Extracting text from a PDF (the PDF-extraction family).

Generating a PDF (the PDF-generation family).

Merging PDFs (the PDF-merging family).

Splitting a PDF (the PDF-splitting family).

Rotating a PDF (the PDF-rotation family).

Filling a PDF form (the PDF-form-filling family).

Watermarking a PDF (the PDF-watermarking family).

Redacting a PDF (the PDF-redaction family).

Compressing a PDF (the PDF-compression family).

Annotating a PDF (the PDF-annotation family).

Checking whether a container number string is well-formed (the container-number-validation family).

Checking whether a ship number string is well-formed (the IMO-validation family).

Checking whether a subscriber identity string is well-formed (the IMSI-validation family).

Checking whether a tax identifier string is well-formed (the VATIN-validation family).

Checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family).

Checking whether a classification string is well-formed (the classification-validation family).

Checking whether a six-character classification string is well-formed (the CFI-validation family).

