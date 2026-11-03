# Diagrams extracted from the user-supplied Reducto parse

Job ID: `8442cbc6-e663-48c2-beea-8889e10bf355`. Seven original Figure captions are copied below without changing their content. The [complete original parse](parsed-screenshots.json) also contains browser controls, call windows and other UI text. Source page numbers and normalized bounding boxes come from the parse; no individual-node bounding boxes were supplied.

Coordinates are [left, top, width, height], normalized to the full page with top-left origin. Block indices are zero-based within result.chunks[0].blocks.

## Page 1

JSON pointer: `/result/chunks/0/blocks/18`.
Figure box: `[0.16, 0.265, 0.564, 0.64]`.

A flowchart showing a hierarchy from DPDHL through DHL to three connected branches.

- DPDHL → DHL
- DHL → GLOBAL FORWARDNG
- DHL → Supply Chain
- DHL → DHL FREIGHT

## Page 2

JSON pointer: `/result/chunks/0/blocks/46`.
Figure box: `[0.15, 0.263, 0.665, 0.642]`.

DHL organizational chart with a top-level DHL node and branches to three units, plus a separate DHL GSC node. The Global Forwarding branch continues through CEO to a selected node labelled “cid”; a separate India branch also ends at CEO.

<mermaid>
flowchart TB
    A["DHL"]
    B["DHL GSC"]
    C["GLOBAL<br>FORWARDNG"]
    D["Supply Chain"]
    E["DHL FREIGHT"]
    F["CEO"]
    G["cid"]
    H["INDIA DHL GLOBAL<br>FORWARDNG"]
    I["CEO"]
    A --> C
    A --> D
    A --> E
    C --> F
    F --> G
    H --> I
</mermaid>

## Page 3

JSON pointer: `/result/chunks/0/blocks/72`.
Figure box: `[0.152, 0.261, 0.676, 0.644]`.

Organizational chart showing a global forwarding hierarchy and a separate India DHL global forwarding hierarchy.

- GLOBAL FORWARDNG → CEO → CIO → Regional CIOs
- INDIA DHL GLOBAL FORWARDNG → CEO
- Other visible labels: DHL GSC; Supply Chain; DHL FREIGHT.

## Page 4

JSON pointer: `/result/chunks/0/blocks/98`.
Figure box: `[0.15, 0.265, 0.68, 0.63]`.

Organization chart with a CIO-to-VPs hierarchy and a separate India DHL Global Forwarding-to-CEO hierarchy.

- CIO → Regional CIOs → VPs → VPs (selected)
- INDIA DHL GLOBAL FORWARDNG → CEO

## Page 5

JSON pointer: `/result/chunks/0/blocks/123`.
Figure box: `[0.15, 0.265, 0.688, 0.64]`.

A partially visible flowchart on a grid canvas, with a selected node and a downward connector to a finance node.

- DHL FREIGHT: rounded rectangle with a downward arrow entering from above.
- GLOBAL FORWARDNG: selected rounded rectangle, with a downward arrow to Finance.
- Finance: rounded rectangle below GLOBAL FORWARDNG.

## Page 6

JSON pointer: `/result/chunks/0/blocks/147`.
Figure box: `[0.15, 0.26, 0.63, 0.635]`.

Flowchart of freight, customs-clearance, and finance activities.

- DHL FREIGHT
- GLOBAL FORWARDNG
- Customs Clearance
- Finance

Connections:
- GLOBAL FORWARDNG → Customs Clearance (plain line)
- GLOBAL FORWARDNG → Finance (downward arrow)
- An additional downward arrow points to DHL FREIGHT from an off-canvas source.

## Page 7

JSON pointer: `/result/chunks/0/blocks/171`.
Figure box: `[0.15, 0.263, 0.685, 0.642]`.

A partially visible logistics workflow centered on GLOBAL FORWARDNG, with branches to GPAM, Customs Clearance, and Finance.

- GLOBAL FORWARDNG → GPAM (left)
- GLOBAL FORWARDNG → Customs Clearance (right)
- GLOBAL FORWARDNG → Finance (down)
- GLOBAL FORWARDNG → 10 different (up)
- An incoming arrow points to DHL FREIGHT.
