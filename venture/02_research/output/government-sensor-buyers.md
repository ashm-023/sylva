# Can the soil node be sold to governments?

23 December 2026. Private buyers are covered in [soil-data-buyers.md](soil-data-buyers.md).

**Verdict: not for EU compliance. A small city tree-watering niche exists, but it needs a different device.**

Labels: *verified* = read at source; *single-source* = one source or a search excerpt; *estimate* = our own.

## The law

[Directive (EU) 2025/2360](https://eur-lex.europa.eu/eli/dir/2025/2360/oj/eng), the Soil Monitoring Law (all verified).

| Duty | Date |
|---|---|
| In force | 16 December 2025 |
| National law | 17 December 2028 |
| First soil measurements | 17 December 2030 |
| First health assessment | 17 December 2031 |
| First report | 17 June 2032 |

- Measurement repeats every six years. The 2050 healthy-soil goal is not binding.
- Measurement is by taking soil samples (Article 9(3)); most descriptors use laboratory methods (Annex II).
- "Sensor", "proximal" and "temperature" appear nowhere in the text. "Moisture" appears twice, neither time as a descriptor.
- Electrical conductivity is a descriptor, but the reference is a laboratory method. Another method needs a validated transfer function, and areas not at risk of salinisation can be excluded.
- Opening: a country may add its own descriptors (Article 7(7)). None was found adding moisture; this was not searched country by country.

## What governments buy

TED notices: `https://ted.europa.eu/en/notice/-/detail/NUMBER`.

| Buyer | Bought | Value | Label |
|---|---|---|---|
| [Erlangen](https://www.koinno.de/fileadmin/user_upload/praxisbeispiele/KOINNO-Praxisbeispiel_2023_121_Smartes_Sensornetz_zur_UEberwachung_der_Wasserverfuegbarkeit_von_Baeumen.pdf), about 2023 | 70 tree sensors to 90 cm and 16 weather stations, from university spin-off Agvolution | Not found | verified |
| Karlsruhe, 2025 (689676-2025, 796202-2025) | Specified six depths to 90 cm, IP67, 5-year battery, LoRaWAN; closed without award | None | verified |
| Augsburg, 2025 (274470-2025) | Tree-watering software including sensors | EUR 399,485 | verified |
| Antwerp, 2024 (413047-2024) | Mixed water and soil moisture sensors | EUR 297,660 | verified |
| Dutch water boards, 2024 (646984-2024) | A soil moisture information service, not devices | EUR 1,520,600 | verified |
| EU LUCAS samples (769329-2024, 129163-2025) | Laboratory analysis | EUR 4.4m tendered | verified |
| [Indiana mesonet](https://ag.purdue.edu/indiana-state-climate/wp-content/uploads/2026/10/PU_MESONET_SITEHOST_SHEET.pdf) | Research-grade stations | About $40,000 each | verified |

No national soil inventory was found buying in-ground sensors. Spain's irrigation digitalisation money (PERTE) had to be spent by 30 June 2026 (verified); no successor was found.

## Our device against that market

- One probe at 15-20 cm; buyers ask for several depths to 60-90 cm.
- An [independent test](https://gi.copernicus.org/articles/9/117/2020/) of comparable low-cost sensors found 8-10 percentage points of field error (verified). Good for trends, not absolute values without site calibration.
- A finished Dragino LoRaWAN sensor retails at about GBP 108 (single-source), so low cost is not an advantage.
- Selling in the EU needs CE marking and cybersecurity compliance; full Cyber Resilience Act duties start 11 December 2027 (verified).
- Size: 100 sensors at EUR 300-1,000 gives EUR 30,000-100,000 per city (estimate). The total market is unknown.

## Cheapest test

Ask five city tree departments what they use, what they pay per sensor, and whether they would host ten free units beside a reference probe. Stop if none agrees.
