import pytest

import jbpy


def test():
    tre = jbpy.tre_factory("SECURA")
    assert tre["SECURITY"].size == 0
    tre["SECLEN"].value = 20
    assert tre["SECURITY"].size == 20


@pytest.mark.parametrize(
    "cls,prefix",
    [
        (jbpy.core.FileHeader, "F"),
        (jbpy.core.ImageSubheader, "I"),
        (jbpy.core.GraphicSubheader, "S"),
        (jbpy.core.TextSubheader, "T"),
        (jbpy.core.DataExtensionSubheader, "DE"),
    ],
)
def test_copy_secflds(cls, prefix):
    # these classification fields are set for testing purposes only
    fields = {
        "SCLAS": "S",
        "SCLSY": "US",
        "SCODE": "code words",
        "SCTLH": "AB",
        "SREL": "Instructions",
        "SDCTP": "DD",
        "SDCDT": "20151021",
        "SDCXM": "why",
        "SDG": "R",
        "SDGDT": "19851026",
        "SCLTX": "some text",
        "SCATP": "O",
        "SCAUT": "Respect my",
        "SCRSN": "X",
        "SSRDT": "19551105",
        "SCTLN": "8675309",
    }
    other = cls("test")
    for name, value in fields.items():
        other[f"{prefix}{name}"].value = value

    secura = jbpy.tre_factory("SECURA")
    secura["SECFLDS"].copy_from(other)
    for name, expected in fields.items():
        assert secura["SECFLDS"][name].value == expected
