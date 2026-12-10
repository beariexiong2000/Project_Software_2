# Journey to the West – Web Game Project

## Group 3 members
Chebet, Ruvindi, Xuehua, Qiang
Information Technology, starting in Autumn 2026, Metropolia  

## Team Members & Responsibilities

A **Manager** is responsible for 
-understanding the requirements of their assigned area, 
-breaking down larger tasks into smaller manageable tasks, 
-estimating the time needed
-maintaining the quality of the work within that area.
-......

| Team Member | Role |
| Chebet | HTML / Structure Manager |
| Vindi | CSS / UI Manager |
| Xuehua | Flask / Backend Manager |
| Qiang | API & JavaScript Manager |

## Project Overview

This game is adapted by Xuehua from the classic Chinese novel *Journey to the West*. The player take on the role of **Xuan-zang**, who must make a series of choices throughout the journey to build his own team of companions: **Wukong, Bajay, and Sandy**. Each decision influences the trust between Xuan-zang and his companions, ultimately shaping the team's overall trust score and determining the final ending.

- **Target Audience:** Players aged 12 and above.
- **Core Gameplay:** Explore three chapters, collect items, interact with characters, recruit disciples, and build Team Trust through decision-making.
- **Educational Value:** Introduces players to classical Chinese literature, mythology, and the historical journey of Xuanzang.
- **Accessibility:** The game can be played directly in a web browser without installing a separate game application.

## Game Features

- Three story-driven chapters inspired by *Journey to the West*
- Interactive dialogue and decision-making
- Item collection and inventory management
- Character recruitment
- Relationship and Team Trust system
- Game progress and status tracking
- Save and load functionality
- Game endings based on player decisions

## Tech Stack

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python, Flask
- **Python Dependencies:** Flask, Flask-CORS
- **Data & Persistence:** JSON-based game state and local save file

## Project Structure

```text
├── app.py
├── README.md
├── .gitignore
├── savegame.json
└── static/
    ├── game.js
    ├── CSS_VINDI/
    │   ├── STYLE.CSS
    │   └── image/
    └── html/
        ├── index.html
        ├── home.html
        ├── guide.html
        ├── chapterOne.html
        ├── chapterTwo.html
        ├── chapterThree.html
        ├── status.html
        ├── game_result.html
        └── images/
```

### Main Components

- `app.py` — Flask application, page routing, API endpoints, and game state management.
- `game.js` — Frontend game logic, API calls, and dynamic interface updates.
- `STYLE.CSS` — Game layout, visual styling, and animations.
- `savegame.json` — Stores saved game progress.
- `static/html/` — Individual game pages.
- `static/html/images/` — Scene, character, and item artwork.

## Installation & Setup

### Prerequisites

- Python 
- pip
- A modern web browser

### 1. Open the game

Open the following address in your web browser:

http://127.0.0.1:5000

## How to Play

1. Enter your player name and age.
2. Select New Game from the main menu.
3. Explore each chapter and interact with characters and items.
4. Make decisions to recruit disciples and build Team Trust.
5. Check your inventory, relationships, and progress on the Status Page.
6. Save your progress or continue the journey until the final ending.

## Game Chapters

| Chapter | Location | Character | Item |
| --- | --- | --- | --- |
| 1 | Five Elements Mountain | Sun Wukong (Monkey King) | Peach |
| 2 | Gao Village | Zhu Bajie (Pigsy) | Steamed Bun |
| 3 | Flowing Sands River | Sha Wujing (Sandy) | Skull Necklace |

## Limitations & Roadmap

### As a Course / Academic Project
- **Visual & Narrative Polish:** Artwork style across scenes and characters can be made more consistent, and subtle animations/motion effects can be added to bring static scenes to life. Longer story passages can also be split across more pages or steps to reduce reading load.
- **Architecture & Workload Balance:** The backend is currently lightweight, and responsibility boundaries between the frontend and backend can be further balanced and refined.

### As a Commercial Game Concept
- **Richer Perspectives & Branching:** Expand into multi-threaded storylines, deeper character perspectives, and richer narrative arcs—envisioning a darker, weightier tone inspired by a blend of *Elden Ring* and *The Last of Us*.
