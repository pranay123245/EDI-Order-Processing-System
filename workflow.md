# Workflow

```text
Synthetic X12 850 file
        |
        v
Parse selected segments (BEG, N1, PO1)
        |
        v
Validate purchase order and line items
        |
        +---- invalid ----> Show validation error
        |
        v
Generate JSON and XML outputs
```

This is a demo workflow, not a live IBM Sterling business process.
