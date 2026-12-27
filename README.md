# BCI Control System

An interactive Python desktop prototype for simulating neural signal interpretation, command dispatch, and device state feedback in a Brain-Computer Interface (BCI) workflow.

## Architecture & Scope
- **Entrypoint:** `bci_gui.py` (desktop GUI and simulation driver).
- **Control Flow:** Signal amplitude & command selection -> controller processing -> device state refresh & structured activity log.
- **Design Intent:** Clean separation between UI presentation, command routing, and future hardware/biosignal adapters.

## Key Capabilities
- **Signal-to-Command Dispatch:** Maps simulated neural inputs and manual overrides to actionable device commands.
- **Live State & Telemetry:** Updates device cards (status, speed, power level) and appends timestamped/RTL-aware log entries.
- **Extensible Prototype:** Structured for coursework evaluation and incremental integration with real EEG/biosignal pipelines.

## Quick Start
1. Clone the repository: `git clone https://github.com/Doaaabdulwahab/bci-control-system.git`
2. Enter the folder: `cd bci-control-system`
3. Run the app: `python bci_gui.py`

## Roadmap & Caveats
- Currently operates as a simulated coursework prototype; no physical neuro-hardware is required to run it.
- Planned next steps: extract controller logic into dedicated modules, add `requirements.txt`, and wire real-time signal streams.

---

## نبذة بالعربية
نموذج أولي بلغة Python لمحاكاة تفسير الإشارات العصبية وإرسال أوامر التحكم للأجهزة عبر واجهة رسومية (`bci_gui.py`) مع تحديث فوري للحالة وسجل الأحداث، مصمم للتقييم الأكاديمي والتوسع المستقبلي.
