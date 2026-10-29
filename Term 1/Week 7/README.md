# Term 1 - Week 7: Computer Vision

---

## 1. Homework & workshop assignments -> [`homework/`](homework/)

**What was the assignment?**

**What did I hand in?**
_List the files, or link to them. Notebook exports, screenshots, scripts._

**What did I find difficult, and how did I solve it?**

### Checklist
- [ ] My workshop / homework files are in `homework/`
- [ ] Everything runs without errors, or I explained what does not and why

---


## 2. Hackathon prototype -> [`hackathon/`](hackathon/)

> Your tool and your SDG for this hackathon are announced at the **start of Friday's class**.
> Write them down here once you know them.

## Project title
Invasive or Native?

## My pair partner
Felix Reichle

## Tool we had to use
[Roboflow](https://roboflow.com)

## SDG we had to address
[SDG 15 – Life on Land](https://sdgs.un.org/goals/goal15) (target 15.8: invasive alien species)

## What problem does it solve, and for whom?
Municipal green-space crews and volunteers who maintain verges, parks and waterways in the Netherlands. They regularly run into giant hogweed, Japanese knotweed and Himalayan balsam, three invasive plants that each have a harmless native look-alike. Giant hogweed is the most urgent: its sap causes severe burns in sunlight, yet it looks very much like common hogweed. These users need a quick answer in the field with only a phone: *keep my distance and report it, or leave it?*

## What did you build?
A phone web app. You take or upload a photo of a plant, and a ViT model trained in Roboflow recognises 7 species: 3 invasive plants and 4 native look-alikes. The app then says **Invasive**, **Native** or **Unsure, do not touch**. It explains how to recognise the plant and what to do, and offers a button to report the sighting on [Waarneming.nl](https://waarneming.nl). Two safety rules make it careful on purpose: below 70% confidence it says "Unsure", and if giant hogweed scores 20% or more it always warns.

## Link to the live thing
- **Live app:** [hackathon-7-u97t5prpmjnmzn3wttrzv9.streamlit.app](https://hackathon-7-u97t5prpmjnmzn3wttrzv9.streamlit.app/)
- **Code, test results and data card:** [github.com/Hubertsauce/Hackathon-7](https://github.com/Hubertsauce/Hackathon-7)

## How do I run it?
Open the [live app](https://hackathon-7-u97t5prpmjnmzn3wttrzv9.streamlit.app/) on a phone and take or upload a photo of a plant.

## Who did what?
- **Felix:** collected and cleaned the first 440 photos (the three hogweed classes) with the selection rules, wrote the README and the data card, and made the presentation.
- **Ahmet:** planned the data collection, extended the dataset to 840 photos with the knotweed and balsam pairs, trained the model in Roboflow (versions, split, augmentations), built and deployed the Streamlit app, set up the GitHub repo, and ran the evaluation on the held-out photos.
- **Together:** chose the problem and the species, decided on the safety rules, and checked and tested the results ourselves.

## Ethical reflection – what are the risks of your tool? Who could it harm?
The biggest risk is a giant hogweed being called "Native": someone touches it and gets burned. That is why the app prefers a false alarm over a missed giant hogweed. In our test on 80 unseen photos, none of the 35 invasive plants was called "Native", but that test is small. Our data are online summer photos, so dead stems and young plants in autumn are under-represented and more likely to fail. Any plant outside our 7 species, such as poisonous hemlock, is still forced into one of them. False alarms can waste municipal time or get useful native plants removed, and over-trust could lead someone to cut knotweed, which spreads it. The app is meant as a first check, with an expert confirming every report on Waarneming.nl.

**Full data card:** [DATA_CARD.md](https://github.com/Hubertsauce/Hackathon-7/blob/main/DATA_CARD.md)

### Checklist
- [ ] Prototype code (or export / workflow file) is in `hackathon/`
- [ ] This week's slides are in `hackathon/`
- [ ] The prototype actually runs, and I wrote down how to run it
- [ ] Ethical reflection written above

---

## 3. Presentation -> [`presentation/`](presentation/)

*Only fill this in for the week your group was selected to present. You need at least **one** of these across the whole term.*

- [ ] My group presented in this week
- [ ] Slides are in `presentation/`
- [ ] Proof of the live demo is in `presentation/` (recording, screenshots, or link)

**How did it go? What would I do differently next time?**

---

## 4. Reflection

**What is the most important thing I learned this week?**

**Where does this connect to "AI for Good"?**
_One concrete link to ethics, sustainability or social impact._
