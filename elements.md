# What the page can show

Written by the data side, please don't edit. An element should count something else, or one is missing? File a flag.

## For everybody

| id | Title | What it counts | Charts | Version |
|---|---|---|---|---|
| `boss-facts` | Boss facts | How hard the boss hits the tanks and the raid compared with the other bosses of this raid (the four hardest are heavy, the four softest light), how many players of the chosen role the fast kills had, how long the kill takes, how much damage the raid does in a second, how many died at the planned number, how many pulls other guilds need, and what kills first. | number, table | 1 |
| `boss-gaps` | Largest differences on this boss | What the 25 fastest kills of this boss do differently from other guilds with the same gear, for the chosen role: what to do, their number and the number of the others, and how many of three tests the difference passed. | gaps, table | 1 |
| `consumables` | Consumables | How much of the raid had a flask, elixir, potion, food or oil, as far as the log shows it, and in how many teams anybody had it. | dot-table, table | 1 |
| `damage-taken` | Average damage taken | Damage from enemies for each second of the fight, with what shields absorbed, as Warcraft Logs counts it: all tanks together, each tank, and everybody else, as the average of the 25 fastest kills with the average of other guilds beside it, and the largest single hit on a tank. What players do to themselves (sapper charges, Hellfire, runes) is not part of it and has a column of its own; the Hyjal healer playbook counted both together, so its raid numbers are higher. | bars, table, heat | 2 |
| `deaths-same-time` | Deaths in the same time | Deaths up to the second at which the fastest two or three kills were over, so that a longer fight does not look worse only because it is longer. | two-dots, table | 1 |
| `first-deaths` | First deaths by ability | The first three deaths of each wipe, sorted by the ability that did the most damage to the player in the last 5 seconds. | bars, table | 1 |
| `hits-per-cast` | Hits by ability | How many hits on players come from one cast of an ability. Abilities that hit everybody anyway, or only tanks, are left out. | two-dots, dot-table, table | 1 |
| `kill-chance` | Kill chance by pull | How many teams have the boss down after one pull, two pulls, three pulls of an evening. Teams that stopped without the kill count for as long as they tried. | curve, table | 1 |
| `kills` | The 25 fastest kills | Every one of the 25 kills: place, guild with a link to the log, time, the healers with their healing in a second, the tanks with the damage they took in a second, the damage dealers with their damage in a second, damage from enemies on tanks and raid, what players did to themselves, and deaths. | table | 1 |
| `night-split` | Night split | Minutes of an evening spent in kills, in wipes, on the way back after a wipe, and on the way to the next boss. Breaks of more than ten minutes are left out. | stack, table | 1 |
| `raid-gaps` | Largest differences in this raid | What the fastest kills do differently from other guilds with the same gear, for the chosen role: what to do, their number and the number of the others, and how many of three tests the difference passed. | gaps, table | 1 |
| `spec-consumables` | Consumables and enchants by spec | For each spec: how many players had a consumable in the log, or an enchant, oil or stone in that place of the gear. | dot-table, table | 1 |
| `wipe-health` | Boss health at the wipe | Of all pulls that got the boss down to this health, how many wiped before the next 5 percent were done. | histogram, area, table | 1 |

## For healers

| id | Title | What it counts | Charts | Version |
|---|---|---|---|---|
| `big-hits` | Big hits with a defensive | Of the hits that usually take a third of a tank's health or more, how many fell while the tank had a defensive running, such as Shield Wall, Last Stand, Shield Block, Barkskin or Stoneshield. Also for tanks. | two-dots, table | 1 |
| `cooldown-times` | Big cooldowns by second | The second of the fight at which each spec uses its big cooldowns (a minute or longer) for the first, second and third time. Also for damage dealers. | strip, table | 1 |
| `damage-by-ability` | Damage taken by ability | Damage from enemies on each player in a minute, for each ability, with what shields absorbed; counted only up to the second at which the fastest two or three kills were over, so that a longer fight does not count more. Also for tanks. | two-dots, bars, table | 2 |
| `healer-plan` | Healer plan | The smallest number of healers that at least 3 of the 25 fastest kills got by with, and the healers they used most at that number. Beside it: how many kills had that number, how many players died in them, the smallest number seen at all, and how many healers other guilds bring. | table | 1 |
| `healer-specs` | Healer specs | For each healing spec: in how many of the kills it was there, how much one healer of it healed in a kill and in a second, and how much of the healing came too late to do anything. Shields count as healing, overhealing does not. | dot-table, table | 1 |
| `healers-per-raid` | Healers per raid | How many of the kills had two, three, four healers, with the usual kill time and the deaths at each number. Also for damage dealers. | histogram, bars, table | 1 |
| `how-deaths-came` | How the first deaths came | The first three deaths of each wipe: whether the player lost 70 percent of the health within two seconds, or was below half for three seconds, with or without a heal. | stack, bars, table | 1 |
| `raid-damage` | Raid damage by second | Damage from enemies on the raid over the course of the fight, for each player and second, with what shields took; and in how many of the kills a healer used a big cooldown at that moment. | area, strip, table | 1 |
| `seconds-to-dispel` | Seconds to dispel | How many seconds a harmful effect stays on a player, for effects that can be dispelled. If nobody dispels it, that is until it runs out. | two-dots, table | 1 |
| `spec-cooldowns` | Cooldowns and upkeep by spec | For each spec: how often an ability with a cooldown was used out of the times it was ready, and how much of the time a damage over time effect was on the boss. Also for damage dealers. | two-dots, table | 1 |

## For tanks

| id | Title | What it counts | Charts | Version |
|---|---|---|---|---|
| `add-lifetime` | Add lifetime | How many seconds an add lives, from the moment it is first seen to its death. Also for damage dealers. | two-dots, table | 1 |
| `add-pickup` | Seconds to pick up adds | How many seconds pass from the moment an add is first seen until one of its kind swings at a tank. | two-dots, table | 1 |
| `attacks-on-others` | Attacks on others than tanks | Of the attacks meant for a tank (normal swings, and abilities that mostly hit a tank), how many hit somebody else while a tank was alive. | two-dots, table | 1 |
| `boss-debuffs` | Boss debuffs | How many seconds after the pull a debuff like Sunder Armor is at its full stacks on the boss, and how much of the time after that it stays full. Damage over time is left out. Also for damage dealers. | two-dots, table | 1 |
| `stacks-at-swap` | Stacks at the swap | How many stacks of the debuff the first tank had when the boss turned to the second one, while the first one was still alive; for each number, how many of the kills swapped there. | histogram, table | 1 |
| `stopped-casts` | Stopped casts | Of the enemy spells that somebody interrupted in at least 3 kills, how many casts were stopped and how many came through. Also for damage dealers. | two-dots, bars, table | 1 |
| `tank-plan` | Tank plan | The smallest number of tanks that at least 3 of the 25 fastest kills had, the tanks they used most, and how many stacks of which debuff the first tank had when the second one took over. Beside it: how many kills that rests on, and how many players died in them. | table | 1 |
| `tank-specs` | Tank specs | For each tank spec: in how many of the kills it was there, how much damage from enemies one tank of it took in a second, with what shields absorbed, and how many of the big hits fell while a defensive was running. | dot-table, table | 2 |
| `tanks-per-raid` | Tanks per raid | How many of the kills had one tank, two or more, with the usual kill time and the deaths at each number. | histogram, bars, table | 1 |

## For damage dealers

| id | Title | What it counts | Charts | Version |
|---|---|---|---|---|
| `damage-plan` | Damage plan | The largest number of damage dealers that at least 3 of the 25 fastest kills had, how long the kills took, the specs that were there most often, and the boss ability that costs a damage dealer the most seconds of standing still or lying dead. | table | 1 |
| `damage-specs` | Damage specs | For each damage spec: in how many of the kills it was there, how much damage one player of it did in a second, how much of the time that player neither cast nor hit (pauses of more than 3 seconds), and deaths in a kill. Players whose spec Warcraft Logs does not know stand under their class. | dot-table, table | 1 |
| `damage-while-active` | Damage while active | Damage of all damage dealers for each second in which they cast or hit; pauses do not count. | two-dots, table | 1 |
| `kill-time-gap` | Kill time gap by cause | The seconds between a typical fast kill and a typical kill of other guilds, split into what they come from: number of damage dealers, deaths, standing still, gear, damage while active, and the health there was to kill. | waterfall, table | 1 |
| `seconds-lost` | Seconds lost by mechanic | Seconds in which a damage dealer neither cast nor hit (pauses of more than 3 seconds) or lay dead, sorted by the boss ability that came at that moment; counted only up to the second at which the fastest two or three kills were over. | bars, two-dots, table | 1 |
