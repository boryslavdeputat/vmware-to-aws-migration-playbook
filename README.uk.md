# VMware → AWS - повний корпоративний плейбук міграції

**Мови:** [English](README.md) · [Українська](README.uk.md)

> Корпоративний плейбук міграції від [Boryslav Deputat](https://github.com/boryslavdeputat) - Cloud / SRE / Platform.  
> Зроблено з **KLAV (UA AI) / КЛАВ (УКР ШІ)**.  
> Сайти: [Portfolio](https://boryslavdeputat.com/) · [ClawDBot](https://clawdbot.llc/) · [AI hub](https://boryslavdeputat.github.io/boryslavdeputat/)

**Сестринський плейбук:** [VMware to Azure](https://github.com/boryslavdeputat/vmware-to-azure-migration-playbook)

**Аудиторія:** керівництво, PMO, системні адміністратори, DevOps/SRE, мережеві інженери.

Повний **програмний комплект** переносу **on-prem VMware → AWS**: ролі, AD/DC, мережа, агенти міграції, cutover, вартість.


## Оновлення 2027

Дата поновлення Broadcom тепер є дедлайном програми, дискавері йде через AWS Transform з AI-оцінкою на 30 днях даних, а лендінг зона потребує AI акаунта, GPU квоти і приватних ендпоінтів моделей уже з Wave 0. Деталі: [docs/2027-update.md](docs/2027-update.md).

## Коротко для менеджменту

1. Discovery усієї інфраструктури та залежностей.  
2. Landing zone у AWS.  
3. Гібридна мережа (DX/VPN).  
4. Стратегія **Domain Controllers / AD**.  
5. Реплікація через **AWS Application Migration Service (MGN)**.  
6. Хвилі (waves) + freeze + rollback.  
7. Decommission on-prem після hypercare.

## Карта ролей

| Роль | Документ |
|------|----------|
| Керівництво | `docs/00_EXECUTIVE_OVERVIEW.md` |
| Sysadmin | `docs/07_SYSADMIN_RUNBOOK.md`, `docs/05_ACTIVE_DIRECTORY_DC.md` |
| DevOps | `docs/08_DEVOPS_RUNBOOK.md` |
| Network | `docs/04_NETWORK_TUNNELS.md`, `docs/09_NETWORK_ENGINEER_RUNBOOK.md` |
| Контакти AWS | `docs/01_RACI_CONTACTS.md` |

Технічна глибина англійською в `docs/` (однакові файли для всієї команди). Український README - навігація і summary; за потреби дублюйте ключові CAB-шаблони з `templates/`.

## Відмова від відповідальності

Освітній і операційний матеріал. Перевіряйте compliance, контракти і SLO. Суми вартості - **орієнтовні** - беріть AWS/Azure Pricing Calculator і ваші EDP / EA ставки.

## Автор

**Boryslav Deputat** - Austin, TX · info@boryslavdeputat.com · https://boryslavdeputat.com/

## Ліцензія

MIT - див. [LICENSE](LICENSE).
