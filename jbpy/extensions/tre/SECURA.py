from jbpy import core


class SECFLDS(core.Group):
    """SECURA SECFLDS field"""

    def __init__(self):
        super().__init__("SECFLDS")
        self._extend(core.SecurityFields("Security Fields", "").values())
        self._append(
            core.Field(
                "zero fill",
                "zero fill",
                40,
                charset="\x00",
                decoded_range=core.Constant(b"\x00" * 40),
                converter=core.Bytes(),
                default=b"\x00" * 40,
            )
        )

    def copy_from(
        self,
        other: core.FileHeader
        | core.ImageSubheader
        | core.GraphicSubheader
        | core.TextSubheader
        | core.DataExtensionSubheader,
    ):
        """Copy the security fields from a JBP header or subheader

        Parameters
        ----------
        other : core.FileHeader or core.ImageSubheader or core.GraphicSubheader or core.TextSubheader or core.DataExtensionSubheader
            The JBP group to copy from
        """

        if isinstance(other, core.FileHeader):
            prefix_char = "F"
        elif isinstance(other, core.ImageSubheader):
            prefix_char = "I"
        elif isinstance(other, core.GraphicSubheader):
            prefix_char = "S"
        elif isinstance(other, core.TextSubheader):
            prefix_char = "T"
        elif isinstance(other, core.DataExtensionSubheader):
            prefix_char = "DE"
        else:
            raise RuntimeError(f"Unknown group type: {other}")

        mynames = core.SecurityFields("secura", "")
        othernames = core.SecurityFields("other", prefix_char)
        for myfield, otherfield in zip(mynames, othernames):
            self[myfield].encoded_value = other[otherfield].encoded_value


class SECURA(core.Tre):
    """Extended Security Marking Metadata (SECURA)

    See STDI-0002-1 Volume 1 Appendix AI: SECURA 1.0
    """

    def __init__(self):
        super().__init__("SECURA", "CETAG", "CEL", core.MinMax(251, 99988))

        self._append(
            # FDATTIM description says the range is a byte copy of the FDT field.
            # This is slightly different from the "Value Range" in STDI-0002.
            core.Field(
                "FDATTIM",
                "File Date and Time (FDT)",
                14,
                charset=core.BCSN_I,
                decoded_range=core.DATETIME_REGEX,  # NITF 2.0 omitted
                converter=core.StringAscii(),
                default="-" * 14,
            )
        )
        self._append(
            core.Field(
                "FORMATVER",
                "Format Version Flag",
                9,
                charset=core.BCSA,
                decoded_range=core.Enum(["NITF02.10", "NSIF01.01"]),  # NITF 2.0 omitted
                converter=core.StringAscii(),
                default="NITF02.10",
            )
        )
        self._append(SECFLDS())
        self._append(
            core.Field(
                "SECSTD",
                "Security Standard",
                8,
                charset=core.BCSA,
                converter=core.StringAscii(),
                default="",
            )
        )
        self._append(
            core.Field(
                "SECCOMP",
                "SECURITY Field Compression",
                8,
                charset=core.BCSA,
                decoded_range=core.Enum(["", "GZIP"]),
                converter=core.StringAscii(),
                default="",
            )
        )
        self._append(
            core.Field(
                "SECLEN",
                "SECURITY Length",
                5,
                charset=core.BCSN_PI,
                decoded_range=core.MinMax(0, 99737),
                converter=core.Integer(),
                default=0,
                setter_callback=self._seclen_handler,
            )
        )
        self._append_security(0)

    def _append_security(self, length):
        self._append(
            core.Field(
                "SECURITY",
                "Security Data",
                length,
                converter=core.Bytes(),
                default=b"\0" * length,
            )
        )

    def _seclen_handler(self, field):
        self._remove_all("SECURITY")
        self._append_security(field.value)
