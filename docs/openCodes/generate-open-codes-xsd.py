#!/usr/bin/env python3
"""Generate a standalone value-validation XSD from a validated registry snapshot.

Usage: python generate-open-codes-xsd.py [registry.xml] [output.xsd]
Requires lxml. The registry schema is found next to this script.
This is a demonstration, not a dependency of the ISO 18626 message schema.
"""
from pathlib import Path
import sys
from lxml import etree as E

HERE = Path(__file__).resolve().parent
REG = "https://example.org/iso18626/open-code-registry/sample"
XSD = "http://www.w3.org/2001/XMLSchema"
VALUES = "https://example.org/iso18626/open-code-values/2021/sample"
r = lambda name: f"{{{REG}}}{name}"
x = lambda name: f"{{{XSD}}}{name}"

def generate(registry, output):
    tree = E.parse(str(registry))
    E.XMLSchema(E.parse(str(HERE / "openCodes-2021-registry.xsd"))).assertValid(tree)
    root = tree.getroot()
    schema = E.Element(x("schema"), nsmap={"xs": XSD, "oc": VALUES},
                       targetNamespace=VALUES, elementFormDefault="qualified")
    schema.append(E.Comment(" Unofficial CILLT 2021 snapshot; not a dependency of ISO 18626 message validation. "))
    a = E.SubElement(schema, x("annotation"))
    E.SubElement(a, x("documentation")).text = (
        f"Source: {root.findtext(r('sourceURI'))}; "
        f"source update: {root.findtext(r('sourceLastUpdated'))}; "
        f"sample registry version: {root.findtext(r('registryVersion'))}. "
        "Default enumerations reproduce published lexical values. Registered-only additions "
        "are separate because their scheme URIs were not specified in the source table."
    )
    def add_type(name, datatype, codes, scheme=None):
        # 2021 values are strings; the registry stores this choice explicitly.
        if datatype != "xs:string":
            raise ValueError(f"Unhandled base type in proof of concept: {datatype}")
        typ = E.SubElement(schema, x("simpleType"), name=f"type_{name}")
        ann = E.SubElement(typ, x("annotation"))
        E.SubElement(ann, x("documentation")).text = (
            f"Published scheme URI: {scheme}" if scheme
            else "Registered addition; separate scheme URI not specified in the source."
        )
        restriction = E.SubElement(typ, x("restriction"), base=datatype)
        for code in codes:
            enumeration = E.SubElement(restriction, x("enumeration"), value=code.findtext(r("value")))
            ann = E.SubElement(enumeration, x("annotation"))
            E.SubElement(ann, x("documentation")).text = (
                f"{code.findtext(r('description')) or ''} "
                f"[Added: {code.findtext(r('dateAdded'))}]"
            ).strip()
        E.SubElement(schema, x("element"), name=name, type=f"oc:type_{name}")

    for code_list in root.find(r("defaultCodeLists")):
        add_type(code_list.get("name"), code_list.findtext(r("dataType")),
                 code_list.findall(r("code")), code_list.findtext(r("scheme")))
    registered = root.find(r("registeredAdditions"))
    # Group by category, actual URI and data type; never merge unspecified
    # registry entries into default enumerations.
    groups = {}
    if registered is not None:
        for addition in registered:
            key = (addition.findtext(r("elementName")),
                   addition.findtext(r("scheme")),
                   addition.findtext(r("dataType")))
            groups.setdefault(key, []).append(addition.find(r("code")))
    used_names = set()
    for (category, scheme, datatype), codes in groups.items():
        name = f"{category}Registered"
        if name in used_names:
            raise ValueError("Multiple registered schemes in one category require distinct type names.")
        used_names.add(name)
        add_type(name, datatype, codes, scheme)
    E.indent(schema, space="\t")
    E.ElementTree(schema).write(str(output), xml_declaration=True,
                                encoding="UTF-8", pretty_print=True)
    validator = E.XMLSchema(E.parse(str(output)))
    # Validate every source value against its generated type; ensure arbitrary
    # unsupported values do not pass the closed snapshot's enumeration.
    n = 0
    def check(name, codes):
        nonlocal n
        for code in codes:
            instance = E.Element(f"{{{VALUES}}}{name}")
            instance.text = code.findtext(r("value"))
            validator.assertValid(instance)
            n += 1
        invalid = E.Element(f"{{{VALUES}}}{name}")
        invalid.text = "__NOT_A_REGISTERED_CODE__"
        assert not validator.validate(invalid)
    for code_list in root.find(r("defaultCodeLists")):
        check(code_list.get("name"), code_list.findall(r("code")))
    for (category, scheme, datatype), codes in groups.items():
        check(f"{category}Registered", codes)
    print(f"Validated {n} source values; invalid-value rejection verified for all generated types.")

if __name__ == "__main__":
    generate(Path(sys.argv[1]) if len(sys.argv)>1 else HERE/"openCodes-2021.xml",
             Path(sys.argv[2]) if len(sys.argv)>2 else HERE/"openCodes-2021-values.xsd")
