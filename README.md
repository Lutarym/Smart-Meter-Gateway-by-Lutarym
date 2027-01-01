# PPC Smart Meter Gateway (iMSys) by Lutarym

**English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [日本語](README.ja.md)

This Home Assistant integration reads a **PPC Smart Meter Gateway**
(LTE SMGW) locally through its **HAN interface** and brings the readings of
your German smart electricity meter straight into Home Assistant.

It reads **all readings and evaluation profiles that the gateway provides**,
and each of them gets its own Home Assistant entity. Examples are the grid
draw (OBIS `1-0:1.8.0`), the feed-in (`1-0:2.8.0`) and the evaluation
profiles enabled by your metering point operator. Nothing is preselected or
filtered out: you get everything your gateway offers and decide in Home
Assistant what you want to use. The most important readings are active right
away, while metadata entities that are needed less often are created but
disabled at first, so you can switch them on with one click if needed.

You can also import the **historical consumption data** of your grid operator
afterwards, for example from the customer portal of TraveNetz AG. The import
connects seamlessly to the running Home Assistant statistics, so no later
repair of the values is necessary.

The setup, the entities and the messages are available in German, English,
French and Japanese.

> **Hardware compatibility**
>
> This integration was developed and tested only with a gateway from PPC
> (Power Plus Communications AG), as used for example by TraveNetz AG. Since
> the BSI prescribes a common HAN interface for all smart metering systems in
> its Technical Guideline
> [TR-03109-1](https://www.bsi.bund.de/dok/7614914), the integration may well
> work with gateways of other manufacturers too. This cannot be guaranteed,
> however: the guideline mainly standardises the transport and security layer
> (TLS, HTTP and digest authentication), while the actual procedure behind the
> web interface of the device can differ between manufacturers and is
> implemented here only for PPC devices. If you have a smart metering system
> from another manufacturer, feel free to try the integration and [give me
> feedback](#help--contact). I cannot guarantee that everything runs
> reliably, though.

## Contents

- [Installation](#installation)
- [Setup](#setup)
- [Importing historical data (CSV import)](#importing-historical-data-csv-import)
- [Built-in protection against anomalies](#built-in-protection-against-anomalies)
- [Service reference](#service-reference)
- [Troubleshooting](#troubleshooting)

## Installation

### Via HACS

1. In HACS, open the custom repositories from the menu (**⋮**) under
   Integrations.
2. Enter the URL of this repository and choose the category
   **Integration**.
3. Then install "PPC Smart Meter Gateway (iMSys) by Lutarym".
4. **Restart Home Assistant completely** afterwards.

### Manual

Copy the whole content of `custom_components/lutarym_ppc_smgw/` into the
directory `config/custom_components/lutarym_ppc_smgw/` of your Home Assistant
installation and then restart Home Assistant.

## Setup

Go to Settings, then Devices & services, and add the "PPC Smart Meter
Gateway" integration there with "Add integration". The assistant guides you
through the following steps:

1. First you enter the **host or IP address** of your gateway. The default is
   `172.20.0.1`, and reachability is checked on port 443.
2. Then come the **HAN credentials** you received from your metering point
   operator.
3. Next you **select the meters** that should be created as sensors.
4. Optionally you can also **select evaluation profiles**.
5. Finally you can optionally **import historical data** (more on this in the
   next section).

> **⚠️ Are readings such as the feed-in (`2.8.0`) missing? Then the grid
> operator has to enable them.**
>
> Through the HAN interface the gateway only delivers readings and evaluation
> profiles that your metering point or grid operator has enabled for it. Often
> only the grid draw (`1-0:1.8.0`) is active by default, while the feed-in
> (`1-0:2.8.0`) or other values are missing, even if your meter has long been
> recording them. So if expected values do not show up at all under "Select
> meters" or in the evaluation profiles, this is not caused by this
> integration but by the missing activation. In this case contact your grid
> operator and explicitly ask for the desired OBIS codes to be enabled for the
> HAN interface (for example `1-0:2.8.0` for the feed-in). Once this is done,
> the values appear automatically with the next query.

### Which IP address does my gateway have?

Unfortunately there is no uniform HAN IP across Germany, because it depends on
the metering point operator and the configuration of the gateway. The
following points help:

- The **factory setting of PPC devices** is `192.168.1.200` according to the
  PPC consumer manual.
- **TraveNetz AG** uses `172.20.0.1`, which is also the default of this
  integration and the address it was developed and tested with.
- **With other operators** you usually find the HAN IP in the documents you
  received together with the credentials. If DHCP is enabled in the gateway,
  your router assigns an address automatically; you can then look up in the
  DHCP client list of your router which IP the gateway received. On some
  gateways the DHCP server is disabled, however, so the HAN interface only
  answers at the address fixed by the operator.

If the default does not fit, simply enter the IP address given to you by your
metering point operator in the first step.

At the end of the setup the assistant shows an overview with the result of
each step. You can change the **polling interval** at any time in the options
of the integration. The default is 15 minutes, which matches the read-out
interval of the gateway; less than 5 minutes is not possible.

## Importing historical data (CSV import)

The gateway is only read from the moment of the first setup in Home Assistant,
so without an import the statistics are limited to this period. With a **CSV
import** you add the complete history since the meter was installed, using the
real readings of your grid operator, without any estimation or scaling.

### Getting the CSV from your grid operator

At TraveNetz AG (and probably at other grid operators with a similar customer
portal) you export the consumption values for OBIS `1-0:1.8.0` ("Energie
bezogen") as a CSV file in the online customer portal, ideally for the whole
period from the installation of the meter until today. Both the daily and the
15-minute export are supported; for dynamic electricity tariffs the 15-minute
export is the right one.

> **Important: the CSV should be as recent as possible.**
>
> Download the file from the customer portal immediately before the import, so
> that it reaches the latest available hour and is ideally no more than one
> hour old. The reason is that the imported history is attached to the current
> meter reading of your gateway. If there is a large gap between the end of the
> CSV and now, for example because the file is days old, the imported history
> and the running measurement no longer fit together cleanly. So get the fresh
> CSV first and then import it right away.

### Expected CSV format

The integration expects the export format of the TraveNetz customer portal
with the following properties:

- **Encoding** UTF-8, with or without BOM.
- **Separator** semicolon (`;`).
- **Decimal separator** comma in the German format, for example `0,706622`.
- The **first two lines** are header lines and are skipped automatically.
- **From the third line** on there is one data line per measuring interval
  with these columns:

  | Column | Example content | Meaning |
  |---|---|---|
  | 1 | `24.11.2025 - 00:00:00` | Start of the interval in German local time (`DD.MM.YYYY - HH:MM:SS`) |
  | 2 | `24.11.2025 - 00:15:00` | End of the interval, which gives the interval length |
  | 3 | `0,706622` | average power of this interval in kW (comma as decimal separator) |
  | 4 | `kW` | Unit according to the export |
  | 5 | `E` | Status flag of the grid operator |

  An example line from the 15-minute export looks like this:

  ```
  "24.11.2025 - 00:00:00";"24.11.2025 - 00:15:00";"0,706622";"kW";"E";
  ```

An important note on column 3: it contains the average **power in kW**, not
the amount of energy, even if the export sometimes presents this in a slightly
misleading way. The integration converts this value correctly into kWh by
itself, so you do not have to change anything in the CSV. Both the 15-minute
and the daily export are processed reliably.

The integration recognises missing intervals by a `-` instead of a number. If a
single interval is missing in the middle of the data range, it is filled
linearly between the two neighbouring real values. If intervals are missing at
the very beginning or end, that is before the first or after the last real
measurement, these values are not made up. The change between summer and winter
time in the time zone Europe/Berlin is handled correctly.

Other CSV formats, for example with a comma as separator, with English number
format or with a different column order, are not supported and lead to an error
message during the import.

### What happens during the import

So that the imported history matches the actual meter reading exactly, the
import works in three steps:

1. First the **current meter reading** of your gateway is read (OBIS
   `1-0:1.8.0`, "Energie bezogen").
2. This value is placed on the **last line of your CSV**, that is on the most
   recent point in time in the file.
3. From there the CSV values are entered **backwards into the past** by
   subtracting the consumption hour by hour until the beginning of the file is
   reached.

In this way the end of the imported series is guaranteed to match the real
current meter reading, and the history continues without a gap into the running
recording.

This is exactly why the CSV should be as fresh as possible, as mentioned above:
the closer the last CSV line is to the current time, the more precisely the
imported history fits the real meter reading. If the file is already several
hours or days old, the current value is placed on a point too far in the past,
and the most recent time is missing in the import.

### Import during setup

In the last step of the setup assistant ("Optional: import historical data")
you have two fields. With the **CSV file upload** you upload the exported file.
Under **start value (kWh)** you can optionally enter a starting meter reading if
your CSV does not begin on the day the meter was installed.

If you leave the file upload empty, no import takes place and the integration
is set up normally without historical data. Otherwise the import starts
automatically after the setup, as soon as the entities exist, and reports the
result as a notification in Home Assistant.

So that the imported history connects cleanly to the running statistics, it is
best to set up the integration first, wait for a first live query and only then
import the CSV.

### Importing later (existing installation)

You can also start the import later without setting up the integration again. To
do so, call the service `lutarym_ppc_smgw.import_history` under Developer tools,
Actions:

```yaml
action: lutarym_ppc_smgw.import_history
data:
  csv_path: /config/imsys_export.csv
  start_value: 0
```

For this the CSV file must already be on the Home Assistant host, for example
placed in the directory `/config/` with the File Editor add-on. Adjust the path
and file name in the example accordingly.

Before you start the real import, you can have it calculated safely with
`dry_run: true`. In this mode the service determines the complete result and
reports what it would write, that is the number of hourly points, the breakdown
by month and the calculated start and end value, without actually writing
anything to the statistics. This way you check format and magnitude in advance:

```yaml
action: lutarym_ppc_smgw.import_history
data:
  csv_path: /config/imsys_export.csv
  dry_run: true
```

You can leave out `target_entity` if only one gateway is configured, because
the target entity is then found automatically. With several gateways you have to
specify it explicitly, for example `sensor.ppc_smgw_1_8_0`.

If you run the import again, it completely overwrites a previous import for the
period covered. This is useful, for example, if you want to load a more recent
CSV with more days.

## Built-in protection against anomalies

For sensors with `state_class: total_increasing` the integration relies on the
long-term statistics of Home Assistant itself. They automatically recognise a
falling raw value as a meter reset and still continue the sum correctly. Two
mechanisms make sure that these statistics do not receive faulty data in the
first place.

The first is a **connection tolerance** in the coordinator: up to three
consecutive failed read-out cycles do not make the entity "unavailable"; the
last known value stays active instead. This is important because Home Assistant
can mistake a briefly unavailable entity for a reset. Only if the outage lasts
longer is the entity marked as unavailable as usual.

The second mechanism is a **plausibility check**, also in the coordinator.
Obviously nonsensical readings, that is negative values, backward jumps or an
implausible jump of more than 20 kWh within one cycle, are discarded before they
reach the entity or the statistics. The last known plausible value stays in
place instead, and the real value is taken over in the next plausible cycle.
After an import or a restart the reference value for this check is rebuilt from
the imported final reading or the last known state, so that even the very first
query is protected.

For real gaps in the data, such as after a longer outage beyond the connection
tolerance, the CSV import remains the more accurate way because it uses real
readings instead of an estimate.

## Service reference

| Service | Purpose | Main fields |
|---|---|---|
| `lutarym_ppc_smgw.import_history` | Import historical consumption data | `csv_path`, `start_value` |

All fields of this service are optional:

- `csv_path` is the path to the TraveNetz CSV on the Home Assistant host. This
  is the usual way.
- `start_value` sets the starting meter reading in kWh for the first CSV line.
  The default is 0.
- `target_entity` sets the target entity and is determined automatically if
  there is exactly one gateway.
- `dry_run` triggers a pure test run without writing anything. The default is
  `false`.
- `source_entity`, `start_date` and `monthly_kwh` are for an alternative import
  source from an already existing entity with optional monthly scaling. This is
  a special case you do not need for the normal CSV import.

The complete field descriptions appear directly in the Home Assistant form under
Developer tools, Actions.

## Troubleshooting

**An expected reading is missing, for example the feed-in (`2.8.0`).** As a rule
the grid operator has not enabled this value for the HAN interface, so it is not
a fault of the integration. How to ask for the activation is described in the
highlighted note in the section [Setup](#setup).

**The CSV import fails or reports that there are no usable data lines.** In this
case check the format as described in the section [Expected CSV
format](#expected-csv-format). Portals of other grid operators may use a
different export format that is not supported.

**Several entities with similar names appear after the setup.** This can happen
if the device was set up several times. Check under Developer tools, Statistics
which entity is currently alive, and remove outdated leftovers if needed with
the function for fixing issues in the statistics overview.

**Connection errors appear in the log ("Server disconnected").** Individual,
rare dropouts are tolerated, because the entity stays at the last known value for
up to three consecutive failed cycles. If the connection problems continue,
check the network connection to the gateway and, if necessary, trigger a restart
with the gateway restart button of the integration.

## Help & contact

If you need help with the setup, the CSV import or another problem, feel free to
contact me, most easily through the [issue tracker of this
repository](https://github.com/Lutarym/Smart-Meter-Gateway-by-Lutarym/issues).
Feedback on which metering point operators and gateways work and which do not is
especially welcome, because it helps me to improve the compatibility notes.

## License

GNU General Public License v3.0 (GPL-3.0), see LICENSE.
