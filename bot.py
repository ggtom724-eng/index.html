<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Amigos Bingo</title>
  <script src="https://telegram.org/js/telegram-web-app.js"></script>
  <style>
    :root {
      --accent: #ff9f1a;
      --accent-text: #181512;
      --called-color: #2ecc71;
      --latest-color: #ff5e1a;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: Arial, sans-serif; }
    body {
      background: #181512;
      color: #fff;
      max-width: 480px;
      margin: 0 auto;
      min-height: 100vh;
      padding-bottom: 76px;
    }

    .purple-page {
      background: linear-gradient(180deg, #b898c6 0%, #9b79ad 100%);
      padding: 14px 14px 24px 14px;
      min-height: calc(100vh - 64px);
      color: #fff;
    }
    .page-title-row {
      display: flex;
      justify-content: center;
      align-items: center;
      position: relative;
      margin-bottom: 14px;
    }
    .page-title-row h2 {
      font-size: 22px;
      font-weight: bold;
      color: #fff;
      letter-spacing: 0.3px;
    }
    .refresh-icon-btn {
      position: absolute;
      right: 4px;
      background: transparent;
      border: none;
      color: #fff;
      font-size: 20px;
      cursor: pointer;
      padding: 4px;
    }

    .lobby-wrap {
      background: linear-gradient(180deg, #b898c6 0%, #9b79ad 100%);
      min-height: calc(100vh - 64px);
      padding-bottom: 16px;
    }
    .top-wallet-bar {
      display: flex; justify-content: space-between; align-items: center;
      padding: 10px 14px; background: rgba(0, 0, 0, 0.22); font-size: 13px; font-weight: bold;
    }
    .live-dot { display: inline-flex; align-items: center; gap: 6px; color: #55efc4; }
    .live-dot::before {
      content: ""; width: 8px; height: 8px; border-radius: 50%; background: #2ed573; display: inline-block;
    }
    .wallet-stats { display: flex; gap: 14px; }
    .wallet-stats span { color: #ffeaa7; }

    .section-banner {
      background: rgba(255, 255, 255, 0.14);
      padding: 10px 14px;
      font-weight: bold;
      font-size: 14px;
      letter-spacing: 0.4px;
      border-top: 1px solid rgba(255,255,255,0.12);
      border-bottom: 1px solid rgba(255,255,255,0.12);
    }

    .game-row-card {
      padding: 12px 14px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.14);
      background: rgba(255, 255, 255, 0.05);
    }
    .game-row-main {
      display: grid;
      grid-template-columns: 72px 1fr auto;
      align-items: center;
      gap: 10px;
    }
    .bet-box strong { font-size: 22px; display: block; color: #fff; }
    .bet-box small { font-size: 11px; color: #f1f2f6; font-weight: bold; }
    .win-players-box .win-amt { font-size: 18px; font-weight: bold; color: #ffeaa7; }
    .win-players-box .players-sub { font-size: 12px; color: #f1f2f6; margin-top: 2px; }
    .status-join-box { display: flex; align-items: center; gap: 8px; }
    .status-stack { text-align: right; line-height: 1.25; }
    .pill-active {
      display: inline-block; background: #e17055; color: #fff;
      font-size: 9px; font-weight: bold; padding: 2px 6px; border-radius: 8px;
    }
    .status-ready { display: block; font-size: 12px; font-weight: bold; color: #55efc4; margin-top: 2px; }
    .btn-join {
      background: #2ecc71; color: #fff; border: none; border-radius: 8px;
      padding: 10px 16px; font-weight: bold; font-size: 13px; cursor: pointer;
      box-shadow: 0 3px 0 #219150;
    }
    .btn-join.spin-btn { background: #d63031; box-shadow: 0 3px 0 #991b1b; }
    .btn-try {
      background: #2d3436; color: #fff; border: none; border-radius: 8px;
      padding: 10px 16px; font-weight: bold; font-size: 13px; cursor: pointer;
    }
    .pill-open {
      background: rgba(255,255,255,0.22); color: #fff; font-size: 10px;
      font-weight: bold; padding: 5px 8px; border-radius: 6px;
    }
    .jackpot-wrap { margin-top: 8px; }
    .jackpot-track {
      width: 100%; height: 7px; background: rgba(0,0,0,0.24);
      border-radius: 6px; overflow: hidden;
    }
    .jackpot-fill { height: 100%; background: #ffa502; border-radius: 6px; }
    .jackpot-label {
      text-align: center; font-size: 10px; font-weight: bold;
      color: #ffeaa7; margin-top: 3px; letter-spacing: 0.4px;
    }

    /* Board Selection Screen */
    .selector-wrap {
      display: none;
      background: linear-gradient(180deg, #b898c6 0%, #9b79ad 100%);
      min-height: calc(100vh - 64px);
      padding-bottom: 20px;
    }
    .selector-top-header {
      background: rgba(0,0,0,0.22);
      padding: 10px 12px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .timer-pill {
      background: #e74c3c;
      color: #fff;
      font-weight: bold;
      font-size: 12px;
      padding: 5px 10px;
      border-radius: 14px;
    }
    .toast-banner {
      margin: 8px 10px 0 10px;
      padding: 9px 12px;
      border-radius: 6px;
      font-size: 12px;
      font-weight: bold;
      display: none;
    }
    .toast-banner.success { display: block; background: #27ae60; color: #fff; }
    .toast-banner.info { display: block; background: #e67e22; color: #fff; }
    .toast-banner.warn { display: block; background: #f1c40f; color: #000; }

    .selector-stats-bar {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 6px;
      padding: 8px 10px;
      text-align: center;
      font-size: 11px;
    }
    .sel-stat-box {
      background: #fff;
      color: #333;
      border-radius: 8px;
      padding: 6px 4px;
      box-shadow: 0 2px 6px rgba(0,0,0,0.12);
    }
    .sel-stat-box span { display: block; color: #666; font-size: 10px; }
    .sel-stat-box strong { color: #222; font-size: 12px; }

    .range-switch-row {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
      padding: 0 10px 8px 10px;
    }
    .range-tab-btn {
      background: rgba(255,255,255,0.25);
      color: #fff;
      border: none;
      border-radius: 8px;
      padding: 8px;
      font-size: 12px;
      font-weight: bold;
      cursor: pointer;
    }
    .range-tab-btn.active {
      background: #fff;
      color: #7d5691;
    }

    .boards-100-grid {
      display: grid;
      grid-template-columns: repeat(10, 1fr);
      gap: 4px;
      padding: 0 10px;
    }
    .board-num-btn {
      background: rgba(255,255,255,0.25);
      color: #fff;
      border: 1px solid rgba(255,255,255,0.25);
      border-radius: 5px;
      padding: 7px 0;
      font-size: 11px;
      font-weight: bold;
      cursor: pointer;
      text-align: center;
    }
    .board-num-btn.previewing {
      background: #ffffff;
      color: #181512;
      box-shadow: 0 0 8px #fff;
    }
    .board-num-btn.selected-board {
      background: var(--called-color);
      color: #fff;
      border-color: #fff;
    }

    .board-preview-box {
      margin: 10px 10px 0 10px;
      background: rgba(255,255,255,0.18);
      border-radius: 10px;
      padding: 10px;
      text-align: center;
      min-height: 92px;
      display: flex;
      flex-direction: column;
      justify-content: center;
    }
    .board-preview-title {
      font-size: 13px;
      font-weight: bold;
      color: #ffeaa7;
      margin-bottom: 6px;
    }
    .empty-preview-msg {
      font-size: 12px;
      color: rgba(255,255,255,0.9);
      padding: 12px 6px;
    }
    .mini-preview-grid {
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 4px;
      max-width: 220px;
      margin: 0 auto;
    }
    .mini-cell {
      background: rgba(255,255,255,0.25);
      padding: 5px 0;
      border-radius: 4px;
      font-size: 11px;
      font-weight: bold;
    }
    .mini-cell.free-mini { background: var(--called-color); color: #fff; }

    .added-boards-strip {
      margin: 8px 10px 0 10px;
      font-size: 11px;
      color: #fff;
      background: rgba(0,0,0,0.2);
      padding: 7px 10px;
      border-radius: 8px;
    }

    .selector-bottom-btns {
      display: grid;
      grid-template-columns: 1fr 1.4fr;
      gap: 8px;
      padding: 10px;
    }
    .btn-sel-cancel {
      background: #3498db;
      color: #fff;
      border: none;
      border-radius: 10px;
      padding: 11px 6px;
      font-weight: bold;
      font-size: 12px;
      cursor: pointer;
    }
    .btn-start-now {
      background: #ff9f43;
      color: #fff;
      border: none;
      border-radius: 10px;
      padding: 11px 6px;
      font-weight: bold;
      font-size: 13px;
      cursor: pointer;
    }

    /* Game Arena */
    .arena-wrap {
      display: none;
      background: linear-gradient(180deg, #b898c6 0%, #9b79ad 100%);
      min-height: calc(100vh - 64px);
      padding-bottom: 14px;
    }
    .header {
      background: rgba(0,0,0,0.22);
      padding: 10px 12px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .header-left { display: flex; align-items: center; gap: 8px; }
    .back-lobby-btn {
      background: rgba(255,255,255,0.22); color: #fff; border: none;
      padding: 5px 12px; border-radius: 8px; font-size: 12px; font-weight: bold; cursor: pointer;
    }
    .header h1 { font-size: 17px; color: #fff; letter-spacing: 0.3px; }

    .status-bar {
      display: grid;
      grid-template-columns: repeat(7, 1fr);
      gap: 3px;
      padding: 6px 6px 4px 6px;
      text-align: center;
    }
    .status-box {
      background: #fff;
      color: #333;
      padding: 5px 1px;
      border-radius: 6px;
      box-shadow: 0 2px 4px rgba(0,0,0,0.12);
    }
    .status-box.clickable-status {
      cursor: pointer;
    }
    .status-box span { display: block; color: #666; font-size: 8px; }
    .status-box strong { color: #222; font-size: 10px; }
    .derash-val { color: #e67e22 !important; }
    .bonus-val { color: #27ae60 !important; }

    .arena-controls-strip {
      margin: 4px 6px 6px 6px;
      background: rgba(255,255,255,0.18);
      border-radius: 8px;
      padding: 6px 8px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 6px;
      flex-wrap: wrap;
    }
    .arena-mini-btns { display: flex; gap: 4px; flex-wrap: wrap; }
    .btn-auto { background: #2ecc71; color: #fff; border: none; padding: 5px 8px; border-radius: 6px; font-weight: bold; font-size: 10px; cursor: pointer; }
    .btn-call { background: #ff9f43; color: #fff; border: none; padding: 5px 8px; border-radius: 6px; font-weight: bold; font-size: 10px; cursor: pointer; }
    .btn-reset { background: #e74c3c; color: #fff; border: none; padding: 5px 8px; border-radius: 6px; font-weight: bold; font-size: 10px; cursor: pointer; }
    .btn-finish-round { background: #3498db; color: #fff; border: none; padding: 5px 8px; border-radius: 6px; font-weight: bold; font-size: 10px; cursor: pointer; }

    .mark-mode-btn {
      background: #2ecc71;
      color: #fff;
      border: none;
      border-radius: 6px;
      padding: 5px 8px;
      font-size: 10px;
      font-weight: bold;
      cursor: pointer;
    }
    .mark-mode-btn.manual-on {
      background: #34495e;
      color: #fff;
    }

    .call-colors-strip {
      margin: 0 6px 6px 6px;
      background: rgba(255,255,255,0.18);
      border-radius: 8px;
      padding: 6px 8px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
      font-size: 11px;
    }
    .color-control-item {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      background: rgba(0,0,0,0.22);
      padding: 3px 7px;
      border-radius: 6px;
      font-weight: bold;
    }
    .color-picker-input {
      width: 22px;
      height: 22px;
      border: none;
      background: transparent;
      cursor: pointer;
      padding: 0;
    }
    .reset-colors-btn {
      background: rgba(255,255,255,0.28);
      color: #fff;
      border: none;
      border-radius: 6px;
      padding: 4px 8px;
      font-size: 10px;
      font-weight: bold;
      cursor: pointer;
    }

    .game-container {
      display: grid;
      grid-template-columns: 1.05fr 1.35fr;
      gap: 7px;
      padding: 0 6px 8px 6px;
      align-items: start;
    }

    .caller-grid {
      background: rgba(255,255,255,0.16);
      padding: 5px;
      border-radius: 8px;
    }
    .bingo-letters { display: grid; grid-template-columns: repeat(5, 1fr); gap: 3px; margin-bottom: 4px; text-align: center; }
    .letter { border-radius: 4px; font-weight: bold; font-size: 12px; padding: 5px 0; color: #fff; }
    .b { background: #f1c40f; }
    .i { background: #2ecc71; }
    .n { background: #3498db; }
    .g { background: #e74c3c; }
    .o { background: #9b59b6; }

    .numbers-75 { display: grid; grid-template-columns: repeat(5, 1fr); gap: 2px; }
    .num-cell {
      background: rgba(255,255,255,0.28);
      text-align: center;
      font-size: 11px;
      font-weight: bold;
      padding: 5px 0;
      border-radius: 3px;
      color: #fff;
      transition: all 0.15s ease;
    }
    .num-cell.called {
      background: var(--called-color);
      color: #fff;
    }
    .num-cell.latest-called {
      background: var(--latest-color) !important;
      color: #fff !important;
      box-shadow: 0 0 8px var(--latest-color);
      transform: scale(1.06);
      z-index: 2;
    }

    .right-play-col {
      display: flex;
      flex-direction: column;
      gap: 6px;
    }
    .countdown-banner {
      text-align: center;
      font-size: 12px;
      font-weight: bold;
      color: #ffeaa7;
    }
    .current-call-box {
      background: rgba(255,255,255,0.2);
      border-radius: 8px;
      padding: 8px 10px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .current-call-box span { font-size: 12px; font-weight: bold; color: #fff; }
    .current-ball {
      background: var(--latest-color);
      color: #fff;
      font-weight: bold;
      font-size: 14px;
      padding: 6px 12px;
      border-radius: 6px;
      min-width: 52px;
      text-align: center;
    }
    .recent-calls-strip {
      display: flex;
      gap: 4px;
      overflow-x: auto;
      padding: 2px 0;
      min-height: 24px;
    }
    .mini-call-pill {
      font-size: 10px;
      font-weight: bold;
      padding: 3px 6px;
      border-radius: 10px;
      color: #fff;
      background: var(--called-color);
      flex-shrink: 0;
    }
    .mini-call-pill.latest-pill {
      background: var(--latest-color);
    }

    .stacked-boards-col {
      display: flex;
      flex-direction: column;
      gap: 10px;
      max-height: 54vh;
      overflow-y: auto;
      padding-right: 2px;
    }
    .player-card-item {
      background: rgba(255,255,255,0.2);
      padding: 8px;
      border-radius: 8px;
    }
    .player-card-item.lost-board {
      border: 2px solid #e74c3c;
      opacity: 0.65;
      background: rgba(231,76,60,0.25);
    }
    .player-card-item.won-board {
      border: 2px solid #2ecc71;
      background: rgba(46,204,113,0.22);
    }
    .card-grid { display: grid; grid-template-columns: repeat(5, 1fr); gap: 3px; margin-top: 5px; }
    .card-cell {
      background: rgba(255,255,255,0.32);
      padding: 9px 0;
      text-align: center;
      font-weight: bold;
      font-size: 13px;
      border-radius: 4px;
      cursor: pointer;
      user-select: none;
      color: #fff;
    }
    .card-cell.marked { background: var(--called-color); color: #fff; }
    .card-cell.latest-marked {
      background: var(--latest-color) !important;
      color: #fff !important;
      box-shadow: 0 0 7px var(--latest-color);
    }
    .card-cell.free { background: var(--called-color); color: #fff; }
    .card-cell.win-highlight { background: #ff9f43 !important; color: #fff !important; box-shadow: 0 0 8px #ff9f43; }

    .board-num-caption {
      text-align: center;
      font-size: 11px;
      font-weight: bold;
      color: #fff;
      margin-top: 5px;
    }

    .btn-individual-bingo {
      width: 100%;
      margin-top: 6px;
      background: #ff9f43;
      color: #fff;
      border: none;
      padding: 9px 8px;
      font-size: 13px;
      font-weight: bold;
      border-radius: 7px;
      cursor: pointer;
      box-shadow: 0 2px 0 #d97e24;
    }
    .btn-individual-bingo.lost-btn {
      background: #e74c3c;
      box-shadow: none;
    }
    .btn-individual-bingo.won-btn {
      background: #2ecc71;
      box-shadow: none;
    }
    .btn-individual-bingo:disabled {
      background: #7f8c8d;
      box-shadow: none;
      cursor: not-allowed;
    }

    .winners-box {
      margin: 4px 6px 10px 6px;
      background: rgba(0,0,0,0.34);
      padding: 10px;
      border-radius: 10px;
      font-size: 12px;
    }
    .winners-header-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 6px;
      margin-bottom: 8px;
      flex-wrap: wrap;
    }
    .winners-box h3 { font-size: 13px; color: #ffeaa7; margin: 0; }
    .winner-item {
      background: rgba(255,255,255,0.16); padding: 8px 10px; border-radius: 8px; margin-bottom: 6px;
      display: flex; justify-content: space-between; align-items: center;
      border-left: 4px solid #2ecc71;
    }
    .winner-item.rank-1 { border-left-color: #ffeaa7; background: rgba(255, 234, 167, 0.18); }
    .winner-item.rank-2 { border-left-color: #74b9ff; }
    .winner-item.rank-3 { border-left-color: #ff9f43; }

    /* Secondary Tabs */
    .period-tabs {
      display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px;
      background: rgba(255,255,255,0.16); padding: 5px; border-radius: 12px;
      margin-bottom: 14px;
    }
    .period-btn {
      background: transparent; color: #fff; border: none; padding: 8px 6px;
      border-radius: 9px; font-weight: bold; font-size: 12px; cursor: pointer;
    }
    .period-btn.active { background: #fff; color: #7d5691; }

    .score-badges-row {
      display: flex; justify-content: center; gap: 6px; margin: 10px 0 14px 0;
    }
    .score-badge-circle {
      width: 46px; height: 46px; border-radius: 50%;
      background: rgba(255,255,255,0.2); border: 2px solid rgba(255,255,255,0.35);
      display: flex; align-items: center; justify-content: center;
      font-weight: bold; font-size: 15px; color: #fff;
    }
    .top-players-heading {
      text-align: center; font-size: 15px; font-weight: bold; margin-bottom: 10px;
    }
    .player-rank-card {
      background: rgba(255,255,255,0.18); border-radius: 14px;
      padding: 12px 14px; margin-bottom: 9px;
      display: flex; justify-content: space-between; align-items: center;
    }
    .player-rank-left { display: flex; align-items: center; gap: 12px; }
    .avatar-circle {
      width: 38px; height: 38px; border-radius: 50%;
      display: flex; align-items: center; justify-content: center;
      font-weight: bold; font-size: 14px; color: #fff;
    }
    .rank-name { font-weight: bold; font-size: 14px; }
    .rank-phone { font-size: 11px; color: rgba(255,255,255,0.85); margin-top: 2px; }
    .rank-score { font-size: 17px; font-weight: bold; color: #fff; }

    .mode-switch-bar {
      display: grid; grid-template-columns: 1fr 1fr; gap: 8px;
      background: rgba(255,255,255,0.16); padding: 5px; border-radius: 12px;
      margin-bottom: 12px;
    }
    .mode-switch-btn {
      background: transparent; color: #fff; border: none; padding: 9px;
      border-radius: 9px; font-weight: bold; font-size: 13px; cursor: pointer;
    }
    .mode-switch-btn.active { background: #fff; color: #7d5691; }

    .filter-pills-row {
      display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px;
      margin-bottom: 12px;
    }
    .filter-pills-row.stakes-4 { grid-template-columns: repeat(4, 1fr); }
    .filter-pill-btn {
      background: rgba(255,255,255,0.2); color: #fff; border: none;
      padding: 8px 6px; border-radius: 10px; font-weight: bold; font-size: 11px; cursor: pointer;
    }
    .filter-pill-btn.active-all { background: #fff; color: #7d5691; }
    .filter-pill-btn.active-win { background: #2ecc71; color: #fff; }
    .filter-pill-btn.active-loss { background: #e74c3c; color: #fff; }
    .filter-pill-btn.active-stake { background: #fff; color: #7d5691; }

    .search-input-box {
      width: 100%; background: rgba(255,255,255,0.22);
      border: 1px solid rgba(255,255,255,0.35); border-radius: 12px;
      padding: 10px 12px; color: #fff; font-size: 13px;
      margin-bottom: 12px; outline: none;
    }
    .search-input-box::placeholder { color: rgba(255,255,255,0.8); }

    .history-card {
      background: rgba(255,255,255,0.18); border-radius: 14px;
      padding: 12px 14px; margin-bottom: 10px;
      display: flex; justify-content: space-between; align-items: center;
    }
    .history-left { display: flex; align-items: center; gap: 11px; }
    .status-icon-circle {
      width: 34px; height: 34px; border-radius: 50%;
      display: flex; align-items: center; justify-content: center;
      font-weight: bold; font-size: 15px;
    }
    .icon-loss { background: rgba(231,76,60,0.35); color: #fff; border: 1.5px solid #ff7675; }
    .icon-win { background: rgba(255,159,26,0.35); color: #ffeaa7; }
    .hist-title { font-weight: bold; font-size: 15px; }
    .hist-sub { font-size: 12px; color: rgba(255,255,255,0.9); margin-top: 2px; line-height: 1.35; }
    .history-right { text-align: right; font-size: 12px; line-height: 1.4; }
    .hist-amt-loss { font-weight: bold; font-size: 14px; color: #fff; margin-top: 2px; }
    .hist-amt-win-pill {
      display: inline-block; background: #2ecc71; color: #fff;
      font-weight: bold; font-size: 12px; padding: 3px 8px; border-radius: 8px; margin-top: 3px;
    }

    .verified-phone-bar {
      background: rgba(255,255,255,0.18); border-radius: 12px;
      padding: 11px 14px; margin-bottom: 12px;
      display: flex; justify-content: space-between; align-items: center;
      font-size: 13px; font-weight: bold;
    }
    .verified-tag { color: #55efc4; font-size: 12px; }

    .wallet-main-card {
      background: rgba(255,255,255,0.18); border-radius: 16px;
      padding: 16px; margin-bottom: 14px;
    }
    .main-bal-header {
      display: flex; justify-content: space-between; align-items: center;
      margin-bottom: 12px;
    }
    .main-bal-header span { font-size: 15px; color: rgba(255,255,255,0.92); }
    .main-bal-header strong { font-size: 22px; font-weight: bold; color: #fff; }

    .sub-wallet-row {
      background: rgba(255,255,255,0.14); border-radius: 12px;
      padding: 12px 14px; margin-bottom: 9px;
      display: flex; justify-content: space-between; align-items: center;
      font-size: 14px; font-weight: bold;
    }
    .btn-convert-coin {
      width: 100%; background: #2ecc71; color: #fff; border: none;
      border-radius: 12px; padding: 12px; font-size: 14px; font-weight: bold;
      cursor: pointer; margin-top: 4px; box-shadow: 0 3px 0 #219150;
    }
    .instant-deposit-box {
      margin-top: 10px;
      background: rgba(0,0,0,0.2);
      border-radius: 12px;
      padding: 10px;
      display: flex;
      gap: 8px;
      align-items: center;
    }
    .instant-deposit-input {
      flex: 1;
      background: rgba(255,255,255,0.92);
      color: #222;
      border: none;
      border-radius: 8px;
      padding: 8px 10px;
      font-size: 12px;
      font-weight: bold;
      outline: none;
    }
    .btn-instant-deposit {
      background: #ff9f43;
      color: #fff;
      border: none;
      border-radius: 8px;
      padding: 8px 12px;
      font-size: 12px;
      font-weight: bold;
      cursor: pointer;
      white-space: nowrap;
    }
    .deposit-live-status {
      font-size: 11px;
      color: #55efc4;
      font-weight: bold;
      margin-top: 6px;
      min-height: 14px;
    }

    .section-sub-heading { font-size: 16px; font-weight: bold; margin: 12px 0 10px 0; }
    .tx-card {
      background: rgba(255,255,255,0.18); border-radius: 14px;
      padding: 12px 14px; margin-bottom: 9px;
      display: flex; justify-content: space-between; align-items: center;
    }
    .tx-title { font-weight: bold; font-size: 14px; }
    .tx-date { font-size: 11px; color: rgba(255,255,255,0.85); margin-top: 2px; }
    .tx-amt-loss { color: #ff7675; font-weight: bold; font-size: 14px; text-align: right; }
    .tx-amt-win { color: #ffeaa7; font-weight: bold; font-size: 14px; text-align: right; }
    .tx-status-pill {
      display: inline-block; background: rgba(46,204,113,0.35); color: #fff;
      font-size: 10px; font-weight: bold; padding: 2px 7px; border-radius: 6px; margin-top: 3px;
    }

    .profile-hero { text-align: center; margin-bottom: 16px; }
    .profile-avatar-ring {
      width: 96px; height: 96px; border-radius: 50%; margin: 0 auto 10px auto;
      background: linear-gradient(135deg, #2ecc71, #3498db);
      border: 3px solid rgba(255,255,255,0.8);
      display: flex; align-items: center; justify-content: center;
      font-size: 38px; box-shadow: 0 6px 16px rgba(0,0,0,0.2);
    }
    .profile-name { font-size: 20px; font-weight: bold; }
    .stats-2x2-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-bottom: 18px; }
    .stat-tile {
      background: rgba(255,255,255,0.18); border-radius: 16px;
      padding: 16px 12px; text-align: center;
    }
    .stat-tile-icon { font-size: 22px; margin-bottom: 6px; }
    .stat-tile-label { font-size: 12px; color: rgba(255,255,255,0.9); margin-bottom: 4px; }
    .stat-tile-val { font-size: 18px; font-weight: bold; color: #fff; }
    .settings-heading { font-size: 16px; font-weight: bold; margin-bottom: 10px; }
    .setting-row-card {
      background: rgba(255,255,255,0.18); border-radius: 14px;
      padding: 13px 16px; margin-bottom: 10px;
      display: flex; justify-content: space-between; align-items: center;
      font-size: 14px; font-weight: bold; cursor: pointer;
    }
    .toggle-circle {
      width: 24px; height: 24px; border-radius: 50%;
      background: rgba(255,255,255,0.35); border: 2px solid rgba(255,255,255,0.6);
      transition: all 0.2s;
    }
    .toggle-circle.on { background: #2ecc71; border-color: #fff; }

    .bottom-nav {
      position: fixed; bottom: 0; left: 0; right: 0; max-width: 480px; margin: 0 auto;
      background: #25201b; display: grid; grid-template-columns: repeat(5, 1fr);
      padding: 7px 0; border-top: 1px solid #3a322a; text-align: center; font-size: 11px;
      z-index: 60; color: #b8aba0;
    }
    .nav-item { cursor: pointer; padding: 2px 0; display: flex; flex-direction: column; align-items: center; gap: 2px; }
    .nav-icon { font-size: 17px; }
    .nav-item.active { color: #ff9f43; font-weight: bold; }

    .modal {
      display: none; position: fixed; inset: 0; background: rgba(0,0,0,0.85);
      align-items: center; justify-content: center; padding: 20px; z-index: 100;
    }
    .modal-content {
      background: #25201b; border: 2px solid #ff9f43; color: #fff; padding: 22px; border-radius: 16px;
      text-align: center; width: 100%; max-width: 340px;
    }
    .modal-content.invalid { border-color: #e74c3c; }
    .modal-content h2 { font-size: 24px; margin-bottom: 8px; color: #2ecc71; }
    .modal-content.invalid h2 { color: #ff7675; }
    .modal-content p { font-size: 13px; margin-bottom: 6px; white-space: pre-line; }
    .modal-btns-row {
      display: flex; gap: 8px; justify-content: center; margin-top: 12px; flex-wrap: wrap;
    }
    .modal-content button {
      background: #ff9f43; color: #fff; border: none;
      padding: 10px 18px; border-radius: 20px; font-weight: bold; cursor: pointer;
    }
  </style>
</head>
<body>

  <!-- 1. GAME TAB -->
  <div id="tab-game">
    <div class="lobby-wrap" id="lobbyScreen">
      <div class="top-wallet-bar">
        <div class="live-dot">Live</div>
        <div class="wallet-stats">
          <div>Bonus: <span id="lobbyBonus">7.00</span></div>
          <div>Balance: <span id="lobbyBalance">70.76</span></div>
        </div>
      </div>

      <div class="section-banner">◎ BINGO GAMES</div>
      <div id="bingoGamesList"></div>

      <div class="section-banner">🎡 SPIN GAMES</div>
      <div id="spinGamesList"></div>
    </div>

    <!-- Board Selection Screen -->
    <div class="selector-wrap" id="boardSelectorScreen">
      <div class="selector-top-header">
        <button class="back-lobby-btn" onclick="openLobby()">← Lobby</button>
        <strong style="color:#fff; font-size:14px;">Select Boards</strong>
        <span class="timer-pill" id="selectionTimerBadge">00:30</span>
      </div>

      <div class="toast-banner" id="selectorToast"></div>

      <div class="selector-stats-bar">
        <div class="sel-stat-box"><span>Wallet</span><strong id="selWalletVal">70.76</strong></div>
        <div class="sel-stat-box"><span>Bonus</span><strong id="selBonusVal">7</strong></div>
        <div class="sel-stat-box"><span>Selected</span><strong id="selActiveBoardLabel">-</strong></div>
        <div class="sel-stat-box"><span>Boards</span><strong id="selBoardsCountVal">0/10</strong></div>
      </div>

      <div class="range-switch-row">
        <button class="range-tab-btn active" id="rangeBtn1_100" onclick="switchBoardRange(1, 100)">Boards 1 - 100</button>
        <button class="range-tab-btn" id="rangeBtn101_200" onclick="switchBoardRange(101, 200)">Boards 101 - 200</button>
      </div>

      <div class="boards-100-grid" id="boardsRangeGrid"></div>

      <div class="board-preview-box" id="boardPreviewBox">
        <div class="empty-preview-msg" id="emptyPreviewMsg">
          No board selected yet. Tap any board number above to select.
        </div>
        <div id="populatedPreviewContent" style="display:none;">
          <div class="board-preview-title" id="previewBoardTitle"></div>
          <div class="mini-preview-grid" id="miniBoardPreviewGrid"></div>
        </div>
      </div>

      <div class="added-boards-strip" id="addedBoardsSummary">
        Selected Boards: None yet (Tap any board number to select)
      </div>

      <div class="selector-bottom-btns">
        <button class="btn-sel-cancel" onclick="openLobby()">Cancel</button>
        <button class="btn-start-now" onclick="enterGameArenaFromSelector(true)">Start Now</button>
      </div>
    </div>

    <!-- Game Arena -->
    <div class="arena-wrap" id="gameArenaScreen">
      <div class="header">
        <div class="header-left">
          <button class="back-lobby-btn" onclick="openLobby()">← Lobby</button>
          <h1>Amigos Bingo</h1>
        </div>
      </div>

      <div class="status-bar">
        <div class="status-box"><span>Game</span><strong>AB0101</strong></div>
        <div class="status-box"><span>Derash</span><strong class="derash-val" id="derashDisplay">0 ETB</strong></div>
        <div class="status-box"><span>Bonus</span><strong class="bonus-val" id="bonusDisplay">0 ETB</strong></div>
        <div class="status-box"><span>Players</span><strong id="playersDisplay">12</strong></div>
        <div class="status-box"><span>Stake</span><strong id="stakeDisplay">10</strong></div>
        <div class="status-box"><span>Call</span><strong id="callCount">0</strong></div>
        <div class="status-box clickable-status" onclick="toggleSound()"><span>Sound</span><strong id="statusSoundShort">ON</strong></div>
      </div>

      <div class="arena-controls-strip">
        <button class="mark-mode-btn" id="autoMarkToggleBtn" onclick="toggleAutoMarkMode()">
          Mark: Auto ON
        </button>
        <div class="arena-mini-btns">
          <button class="btn-auto" id="autoCallBtn" onclick="toggleAutoCall()">Auto Call</button>
          <button class="btn-call" onclick="callNextNumber()">Call</button>
          <button class="btn-finish-round" onclick="showAllWinnersSummaryModal()">Winners</button>
          <button class="btn-reset" onclick="startBoardSelectionPhase()">New</button>
        </div>
      </div>

      <div class="call-colors-strip">
        <label class="color-control-item">
          <span>Latest Call:</span>
          <input type="color" class="color-picker-input" id="latestColorPicker" value="#ff5e1a" onchange="setLatestCalledColor(this.value)" />
        </label>
        <label class="color-control-item">
          <span>Called (Same):</span>
          <input type="color" class="color-picker-input" id="calledColorPicker" value="#2ecc71" onchange="setCalledNumbersColor(this.value)" />
        </label>
        <button class="reset-colors-btn" onclick="resetCallColors()">Reset</button>
      </div>

      <div class="game-container">
        <div class="caller-grid">
          <div class="bingo-letters">
            <div class="letter b">B</div>
            <div class="letter i">I</div>
            <div class="letter n">N</div>
            <div class="letter g">G</div>
            <div class="letter o">O</div>
          </div>
          <div class="numbers-75" id="board75"></div>
        </div>

        <div class="right-play-col">
          <div class="countdown-banner" id="callStatusBanner">Count Down • Started</div>

          <div class="current-call-box">
            <span>Current Call</span>
            <div class="current-ball" id="currentBall">--</div>
          </div>

          <div class="recent-calls-strip" id="recentCallsStrip"></div>

          <div class="stacked-boards-col" id="stackedSelectedBoardsContainer"></div>
        </div>
      </div>

      <!-- All Winners List Ordered by Tap Speed (#1, #2, #3...) & Percentage Split -->
      <div class="winners-box">
        <div class="winners-header-row">
          <h3>🏆 Winners (ቅደም ሰዓብ ፍጥነት & ፐርሰንት)</h3>
        </div>
        <div id="winnersList">
          <div style="opacity:0.8;">No winners yet. ዝቀደመ ቀዳማይ ብዙሕ ፐርሰንት ይወስድ።</div>
        </div>
      </div>
    </div>
  </div>

  <!-- 2. SCORES TAB -->
  <div id="tab-scores" class="purple-page" style="display:none;">
    <div class="page-title-row">
      <h2>SCORE BOARD</h2>
      <button class="refresh-icon-btn" onclick="renderScoresTab()">↻</button>
    </div>

    <div class="period-tabs">
      <button class="period-btn active" id="period-today" onclick="setScorePeriod('today')">Today</button>
      <button class="period-btn" id="period-week" onclick="setScorePeriod('week')">This Week</button>
      <button class="period-btn" id="period-month" onclick="setScorePeriod('month')">This Month</button>
    </div>

    <div class="score-badges-row">
      <div class="score-badge-circle">A</div>
      <div class="score-badge-circle">KJ</div>
      <div class="score-badge-circle">M</div>
      <div class="score-badge-circle">KF</div>
      <div class="score-badge-circle">A</div>
    </div>

    <div class="top-players-heading" id="topPlayersTitle">Top Players (27)</div>
    <div id="scoresListContainer"></div>
  </div>

  <!-- 3. HISTORY TAB -->
  <div id="tab-history" class="purple-page" style="display:none;">
    <div class="page-title-row">
      <h2>Bingo History</h2>
      <button class="refresh-icon-btn" onclick="renderHistoryTab()">↻</button>
    </div>

    <div class="mode-switch-bar">
      <button class="mode-switch-btn active" id="histModeRecent" onclick="setHistoryMode('recent')">Recent Games</button>
      <button class="mode-switch-btn" id="histModeMine" onclick="setHistoryMode('mine')">My Games</button>
    </div>

    <div id="myGamesFilters" style="display:none;">
      <div class="filter-pills-row">
        <button class="filter-pill-btn active-all" id="myFilterAll" onclick="setMyHistoryFilter('all')">All Games</button>
        <button class="filter-pill-btn" id="myFilterWins" onclick="setMyHistoryFilter('win')">Wins</button>
        <button class="filter-pill-btn" id="myFilterLosses" onclick="setMyHistoryFilter('loss')">Losses</button>
      </div>
    </div>

    <div id="recentGamesFilters">
      <div class="filter-pills-row stakes-4">
        <button class="filter-pill-btn active-stake" id="stakeFilter10" onclick="setRecentStakeFilter(10)">10 Birr</button>
        <button class="filter-pill-btn" id="stakeFilter20" onclick="setRecentStakeFilter(20)">20 Birr</button>
        <button class="filter-pill-btn" id="stakeFilter50" onclick="setRecentStakeFilter(50)">50 Birr</button>
        <button class="filter-pill-btn" id="stakeFilter100" onclick="setRecentStakeFilter(100)">100 Birr</button>
      </div>
      <input
        type="text"
        class="search-input-box"
        id="historySearchInput"
        placeholder="Search by game number..."
        oninput="renderHistoryTab()"
      />
    </div>

    <div id="historyListContainer"></div>
  </div>

  <!-- 4. WALLET TAB -->
  <div id="tab-wallet" class="purple-page" style="display:none;">
    <div class="page-title-row">
      <h2>Wallet</h2>
      <button class="refresh-icon-btn" onclick="renderWalletTab()">↻</button>
    </div>

    <div class="verified-phone-bar">
      <div>👤 <span id="walletPhoneText">0992357222</span></div>
      <div class="verified-tag">✓ Verified</div>
    </div>

    <div class="mode-switch-bar">
      <button class="mode-switch-btn active" id="walletSubBalance" onclick="setWalletSubTab('balance')">Balance</button>
      <button class="mode-switch-btn" id="walletSubHistory" onclick="setWalletSubTab('history')">History</button>
    </div>

    <div id="walletBalanceView">
      <div class="wallet-main-card">
        <div class="main-bal-header">
          <span>Main Balance</span>
          <strong id="walletMainBalance">70.76 Birr</strong>
        </div>

        <div class="sub-wallet-row">
          <div>🪙 Bonus Balance</div>
          <div id="walletBonusBalance">7</div>
        </div>

        <div class="sub-wallet-row">
          <div>🪙 Coins</div>
          <div id="walletCoinsBalance">28</div>
        </div>

        <button class="btn-convert-coin" onclick="convertCoinsToBalance()">↓ Convert Coin</button>

        <div class="instant-deposit-box">
          <input
            type="number"
            min="1"
            step="any"
            id="telebirrDepositAmount"
            class="instant-deposit-input"
            placeholder="Telebirr to 0992357222 (ETB)"
            value="70"
          />
          <button class="btn-instant-deposit" onclick="processInstantTelebirrDeposit()">Send Telebirr</button>
        </div>
        <div class="deposit-live-status" id="telebirrDepositStatus">
          Telebirr Receiver: 0992357222 • Instant (&lt;1s) deposit active
        </div>
      </div>

      <div class="section-sub-heading">Recent Transactions</div>
      <div id="walletRecentTxContainer"></div>
    </div>

    <div id="walletHistoryView" style="display:none;">
      <div class="filter-pills-row stakes-4">
        <button class="filter-pill-btn active-all" id="txFilterDeposits" onclick="setTxFilter('deposits')">Deposits</button>
        <button class="filter-pill-btn" id="txFilterWithdrawals" onclick="setTxFilter('withdrawals')">Withdrawals</button>
        <button class="filter-pill-btn" id="txFilterTransfers" onclick="setTxFilter('transfers')">Transfers</button>
        <button class="filter-pill-btn" id="txFilterOthers" onclick="setTxFilter('others')">Others</button>
      </div>
      <div id="walletFullTxContainer"></div>
    </div>
  </div>

  <!-- 5. PROFILE TAB -->
  <div id="tab-profile" class="purple-page" style="display:none;">
    <div class="profile-hero">
      <div class="profile-avatar-ring">🧑‍🦱</div>
      <div class="profile-name" id="profileDisplayName">Goitom</div>
    </div>

    <div class="stats-2x2-grid">
      <div class="stat-tile">
        <div class="stat-tile-icon">👛</div>
        <div class="stat-tile-label">Balance</div>
        <div class="stat-tile-val" id="profileBalanceVal">70.76 Birr</div>
      </div>
      <div class="stat-tile">
        <div class="stat-tile-icon">👛</div>
        <div class="stat-tile-label">Bonus Wallet</div>
        <div class="stat-tile-val" id="profileBonusVal">7</div>
      </div>
      <div class="stat-tile">
        <div class="stat-tile-icon">🪙</div>
        <div class="stat-tile-label">Total Coins</div>
        <div class="stat-tile-val" id="profileCoinsVal">28</div>
      </div>
      <div class="stat-tile">
        <div class="stat-tile-icon">🏆</div>
        <div class="stat-tile-label">Games Won</div>
        <div class="stat-tile-val" id="profileWinsVal">14</div>
      </div>
    </div>

    <div class="settings-heading">Settings</div>

    <div class="setting-row-card" onclick="toggleSound()">
      <div>🔊 Sound</div>
      <div class="toggle-circle on" id="profileSoundToggle"></div>
    </div>

    <div class="setting-row-card" onclick="toggleDarkMode()">
      <div>🌙 Dark Mode</div>
      <div class="toggle-circle" id="profileDarkToggle"></div>
    </div>

    <div class="setting-row-card" onclick="inviteFriends()">
      <div>👥 Invite Friends</div>
      <div style="font-size:13px; color:rgba(255,255,255,0.85);">Share &gt;</div>
    </div>
  </div>

  <!-- BOTTOM NAVIGATION -->
  <div class="bottom-nav">
    <div class="nav-item active" id="nav-game" onclick="switchMainTab('game')">
      <span class="nav-icon">🎮</span>
      <span>Game</span>
    </div>
    <div class="nav-item" id="nav-scores" onclick="switchMainTab('scores')">
      <span class="nav-icon">🏆</span>
      <span>Scores</span>
    </div>
    <div class="nav-item" id="nav-history" onclick="switchMainTab('history')">
      <span class="nav-icon">🕒</span>
      <span>History</span>
    </div>
    <div class="nav-item" id="nav-wallet" onclick="switchMainTab('wallet')">
      <span class="nav-icon">👛</span>
      <span>Wallet</span>
    </div>
    <div class="nav-item" id="nav-profile" onclick="switchMainTab('profile')">
      <span class="nav-icon">👤</span>
      <span>Profile</span>
    </div>
  </div>

  <!-- RESULT MODAL -->
  <div class="modal" id="resultModal">
    <div class="modal-content" id="resultBox">
      <h2 id="modalTitle">WINNERS</h2>
      <p id="modalLine1"></p>
      <p id="modalLine2"></p>
      <div class="modal-btns-row">
        <button onclick="startNewGameNow()">Play Again</button>
      </div>
    </div>
  </div>

  <script>
    const tg = window.Telegram && window.Telegram.WebApp ? window.Telegram.WebApp : null;
    if (tg) {
      tg.ready();
      tg.expand();
    }

    const TELEBIRR_DEPOSIT_PHONE = "0992357222";
    const urlParams = new URLSearchParams(window.location.search);
    const initialStakeParam = (urlParams.get("stake") || "10").toLowerCase();
    const autoOpenFromUrl = urlParams.has("stake");

    const LOBBY_BINGO_ROOMS = [
      { stake: 10, label: "10", unit: "ETB", win: 104, players: 13, active: 1, status: "READY", jp: 417.2, jpMax: 1000, isDemo: false },
      { stake: 20, label: "20", unit: "ETB", win: 0, players: 0, active: 0, status: "READY", jp: 114, jpMax: 1000, isDemo: false },
      { stake: 50, label: "50", unit: "ETB", win: 0, players: 0, active: 0, status: "READY", jp: 98, jpMax: 1000, isDemo: false },
      { stake: 100, label: "100", unit: "ETB", win: 0, players: 0, active: 0, status: "READY", jp: 260, jpMax: 1000, isDemo: false },
      { stake: 0, label: "FREE", unit: "DEMO", win: 0, players: 0, active: 0, status: "DEMO", jp: 0, jpMax: 1000, isDemo: true }
    ];

    const LOBBY_SPIN_ROOMS = [
      { stake: 10, label: "10", unit: "ETB", win: 40, players: 4, active: 0, status: "READY" },
      { stake: 20, label: "20", unit: "ETB", win: 20, players: 1, active: 0, status: "READY" }
    ];

    const SCOREBOARD_DATA = {
      today: [
        { initials: "A", color: "#f39c12", name: "Ashenafi", phone: "25196**58794", score: 22 },
        { initials: "KJ", color: "#2ecc71", name: "K J F", phone: "25170**71833", score: 21 },
        { initials: "M", color: "#3498db", name: "Mechal", phone: "25191**03937", score: 13 },
        { initials: "KF", color: "#e74c3c", name: "KJ f", phone: "25197**57046", score: 13 },
        { initials: "A", color: "#9b59b6", name: "adane", phone: "25191**42928", score: 8 },
        { initials: "A", color: "#e67e22", name: "Awoke", phone: "25195**24502", score: 8 },
        { initials: "WS", color: "#1abc9c", name: "Well stay", phone: "25191**58820", score: 7 }
      ],
      week: [
        { initials: "KJ", color: "#2ecc71", name: "K J F", phone: "25170**71833", score: 68 },
        { initials: "A", color: "#f39c12", name: "Ashenafi", phone: "25196**58794", score: 59 },
        { initials: "M", color: "#3498db", name: "Mechal", phone: "25191**03937", score: 42 },
        { initials: "A", color: "#e67e22", name: "Awoke", phone: "25195**24502", score: 31 }
      ],
      month: [
        { initials: "KJ", color: "#2ecc71", name: "K J F", phone: "25170**71833", score: 224 },
        { initials: "A", color: "#f39c12", name: "Ashenafi", phone: "25196**58794", score: 196 },
        { initials: "M", color: "#3498db", name: "Mechal", phone: "25191**03937", score: 148 },
        { initials: "KF", color: "#e74c3c", name: "KJ f", phone: "25197**57046", score: 125 }
      ]
    };

    let myHistoryItems = [
      { type: "win", ref: "REC7GipyHG", date: "12/1/2026", time: "09:41 AM", amountText: "70.00birr" },
      { type: "loss", ref: "VK8907", date: "11/16/2026", time: "08:54 PM", amountText: "10birr" },
      { type: "loss", ref: "IK8457", date: "11/16/2026", time: "08:52 PM", amountText: "10birr" },
      { type: "win", ref: "SV2495", date: "11/12/2026", time: "12:15 AM", amountText: "414.38birr" },
      { type: "win", ref: "DQ5435", date: "11/09/2026", time: "10:39 PM", amountText: "432.74birr" }
    ];

    const recentGamesItems = [
      { stake: 10, gameNo: "1095", player: "Bela", refs: "CW9996", board: "#191", calls: 30, date: "12/1/2026", time: "09:42 AM", prize: "101 birr" },
      { stake: 10, gameNo: "1094", player: "Tahir", refs: "VW8960", board: "#25", calls: 30, date: "12/1/2026", time: "09:40 AM", prize: "31.91 birr" },
      { stake: 10, gameNo: "1093", player: "Esmael", refs: "VW8960", board: "#100", calls: 30, date: "12/1/2026", time: "09:40 AM", prize: "31.91 birr" },
      { stake: 10, gameNo: "1092", player: "Sinbo", refs: "VW8960", board: "#20", calls: 30, date: "12/1/2026", time: "09:40 AM", prize: "31.91 birr" },
      { stake: 20, gameNo: "1088", player: "Henok", refs: "RB6066", board: "#26", calls: 27, date: "11/28/2026", time: "11:00 AM", prize: "170 birr" },
      { stake: 50, gameNo: "1087", player: "Ashu", refs: "TY4421", board: "#64", calls: 19, date: "11/28/2026", time: "10:42 AM", prize: "420 birr" },
      { stake: 100, gameNo: "1086", player: "0913215616", refs: "MN8812", board: "#12", calls: 24, date: "11/28/2026", time: "10:15 AM", prize: "880 birr" }
    ];

    let walletTransactions = [
      { category: "others", title: "Money Received (REC7GipyHG)", date: "12/1/2026 09:41 AM", amountStr: "+70.00 Birr", balAfter: "70.76 Birr", status: "Completed" },
      { category: "deposits", title: "Telebirr to 0992357222", date: "12/1/2026 09:41 AM", amountStr: "+70.00 Birr", balAfter: "70.76 Birr", status: "Completed" },
      { category: "withdrawals", title: "Telebirr Withdrawal", date: "11/14/2026 02:20 PM", amountStr: "-50.00 Birr", balAfter: "150.00 Birr", status: "Completed" },
      { category: "transfers", title: "Money Received (3SJLJ6nzF1)", date: "11/16/2026 08:29 PM", amountStr: "+100.00 Birr", balAfter: "100.76 Birr", status: "Completed" }
    ];

    const CONFIG = {
      gameName: "Amigos Bingo",
      derashPercent: 0.80,
      bonusPercent: 0.10,
      playersCount: 12,
      stakeAmount: initialStakeParam === "demo" ? 0 : (parseFloat(initialStakeParam) || 10),
      isDemo: initialStakeParam === "demo",
      autoCallSpeedMs: 3200,
      boardSelectDurationSec: 30,
      maxSelectableBoards: 10,
      multiWinnerSplits: [0.60, 0.25, 0.15],
      useCustomAudioFiles: false,
      audioFolder: "sounds",
      audioExt: "mp3"
    };

    const LETTER_WORDS = { B: "B", I: "I", N: "N", G: "G", O: "O" };

    let userBonus = 7.00;
    let userBalance = 70.76;
    let userCoins = 28;
    let gamesWonCount = 14;
    let darkModeEnabled = false;
    let autoMarkEnabled = true;

    let currentScorePeriod = "today";
    let currentHistoryMode = "recent";
    let currentMyFilter = "all";
    let currentRecentStake = 10;
    let currentWalletSubTab = "balance";
    let currentTxFilter = "deposits";

    let rangeStart = 1;
    let rangeEnd = 100;
    let previewBoardNumber = null;
    let addedBoardNumbers = [];
    let selectionCountdownInterval = null;
    let selectionTimeLeft = CONFIG.boardSelectDurationSec;

    let gameBoardsList = [];
    let claimedBoardsInRound = [];
    let eliminatedBoardsInRound = [];
    let calledNumbers = [];
    let latestCalledNumber = null;
    let allNumbers = Array.from({ length: 75 }, (_, i) => i + 1);
    let autoCallTimer = null;
    let gameStartedAnnounced = false;
    let soundEnabled = true;
    let audioCtx = null;
    let winners = [];
    let roundEndedByWin = false;
    let roundStartTimeMs = Date.now();

    function getCurrentPlayerName() {
      if (tg && tg.initDataUnsafe && tg.initDataUnsafe.user) {
        const u = tg.initDataUnsafe.user;
        return u.first_name || u.username || "Goitom";
      }
      return document.getElementById("profileDisplayName")?.innerText || "Goitom";
    }

    function sendWinnersToTelegram(roundWinners) {
      if (!tg || !tg.sendData) return;
      try {
        tg.sendData(JSON.stringify({
          action: "bingo_winners",
          game: "AB0101",
          winners: roundWinners
        }));
      } catch (e) {}
    }

    function setLatestCalledColor(hexColor) {
      document.documentElement.style.setProperty("--latest-color", hexColor);
    }

    function setCalledNumbersColor(hexColor) {
      document.documentElement.style.setProperty("--called-color", hexColor);
    }

    function resetCallColors() {
      setLatestCalledColor("#ff5e1a");
      setCalledNumbersColor("#2ecc71");
      const latestInp = document.getElementById("latestColorPicker");
      const calledInp = document.getElementById("calledColorPicker");
      if (latestInp) latestInp.value = "#ff5e1a";
      if (calledInp) calledInp.value = "#2ecc71";
    }

    function applyInstantTelebirrDeposit(amountVal, senderRef = null) {
      const amt = parseFloat(amountVal);
      if (isNaN(amt) || amt <= 0) return;
      const startMs = performance.now();
      const refCode = senderRef || ("TB" + Math.floor(100000 + Math.random() * 900000));
      const nowObj = new Date();
      const dateStr = nowObj.toLocaleDateString("en-US");
      const timeStr = nowObj.toLocaleTimeString("en-US", { hour: "2-digit", minute: "2-digit" });

      userBalance += amt;

      walletTransactions.unshift({
        category: "deposits",
        title: `Telebirr Deposit → ${TELEBIRR_DEPOSIT_PHONE} (${refCode})`,
        date: `${dateStr} ${timeStr}`,
        amountStr: `+${amt.toFixed(2)} Birr`,
        balAfter: `${userBalance.toFixed(2)} Birr`,
        status: "Completed"
      });

      walletTransactions.unshift({
        category: "others",
        title: `Money Received (${refCode})`,
        date: `${dateStr} ${timeStr}`,
        amountStr: `+${amt.toFixed(2)} Birr`,
        balAfter: `${userBalance.toFixed(2)} Birr`,
        status: "Completed"
      });

      myHistoryItems.unshift({
        type: "win",
        ref: refCode,
        date: dateStr,
        time: timeStr,
        amountText: `${amt.toFixed(2)}birr`
      });

      const elapsedMs = Math.max(1, Math.round(performance.now() - startMs));
      const statusEl = document.getElementById("telebirrDepositStatus");
      if (statusEl) {
        statusEl.innerText = `+${amt.toFixed(2)} ETB deposited to ${TELEBIRR_DEPOSIT_PHONE} in ${elapsedMs}ms (<1s)!`;
      }

      renderLobby();
      updateSelectorHeaderStats();
      renderWalletTab();
      renderProfileTab();
      renderHistoryTab();
    }

    function processInstantTelebirrDeposit() {
      const inputEl = document.getElementById("telebirrDepositAmount");
      const amt = parseFloat(inputEl ? inputEl.value : "0");
      if (isNaN(amt) || amt <= 0) {
        alert("Enter a valid Telebirr amount.");
        return;
      }
      applyInstantTelebirrDeposit(amt);
    }

    window.addEventListener("message", (event) => {
      const data = event && event.data;
      if (data && (data.type === "telebirr_deposit" || data.telebirrAmount !== undefined)) {
        const targetPhone = String(data.phone || TELEBIRR_DEPOSIT_PHONE);
        if (targetPhone === TELEBIRR_DEPOSIT_PHONE) {
          applyInstantTelebirrDeposit(data.amount || data.telebirrAmount, data.ref);
        }
      }
    });

    function toggleAutoMarkMode() {
      autoMarkEnabled = !autoMarkEnabled;
      const btn = document.getElementById("autoMarkToggleBtn");
      if (autoMarkEnabled) {
        btn.innerText = "Mark: Auto ON";
        btn.classList.remove("manual-on");
        refreshAllBoardMarks();
      } else {
        btn.innerText = "Mark: Manual (Tap)";
        btn.classList.add("manual-on");
      }
    }

    function formatTimerMMSS(sec) {
      const safe = Math.max(0, sec);
      const mins = Math.floor(safe / 60);
      const rem = safe % 60;
      return `${String(mins).padStart(2, "0")}:${String(rem).padStart(2, "0")}`;
    }

    function seededRandom(seed) {
      let x = Math.sin(seed * 9999) * 10000;
      return x - Math.floor(x);
    }

    function getBoardCardMatrix(boardNum) {
      const ranges = [
        [1, 15],
        [16, 30],
        [31, 45],
        [46, 60],
        [61, 75]
      ];
      let seedCounter = boardNum * 137;
      const cols = ranges.map(([min, max]) => {
        let pool = [];
        for (let i = min; i <= max; i++) pool.push(i);
        for (let i = pool.length - 1; i > 0; i--) {
          seedCounter += 1;
          const j = Math.floor(seededRandom(seedCounter) * (i + 1));
          [pool[i], pool[j]] = [pool[j], pool[i]];
        }
        return pool.slice(0, 5);
      });

      const matrix = [];
      for (let r = 0; r < 5; r++) {
        const row = [];
        for (let c = 0; c < 5; c++) {
          if (r === 2 && c === 2) row.push(0);
          else row.push(cols[c][r]);
        }
        matrix.push(row);
      }
      return matrix;
    }

    function showSelectorToast(message, type = "info") {
      const el = document.getElementById("selectorToast");
      el.className = `toast-banner ${type}`;
      el.innerText = message;
    }

    function clearSelectionTimer() {
      if (selectionCountdownInterval) {
        clearInterval(selectionCountdownInterval);
        selectionCountdownInterval = null;
      }
    }

    function updateAddedBoardsSummary() {
      const el = document.getElementById("addedBoardsSummary");
      if (addedBoardNumbers.length === 0) {
        el.innerText = "Selected Boards: None yet (Tap any board number to select)";
      } else {
        el.innerText = `Selected Boards (${addedBoardNumbers.length}): ${addedBoardNumbers.map(b => "#" + b).join(", ")}`;
      }
    }

    function startBoardSelectionPhase() {
      stopAutoCall();
      clearSelectionTimer();
      document.getElementById("resultModal").style.display = "none";

      rangeStart = 1;
      rangeEnd = 100;
      previewBoardNumber = null;
      addedBoardNumbers = [];
      selectionTimeLeft = CONFIG.boardSelectDurationSec;

      document.getElementById("rangeBtn1_100").classList.add("active");
      document.getElementById("rangeBtn101_200").classList.remove("active");
      document.getElementById("selectorToast").className = "toast-banner";
      document.getElementById("selectorToast").style.display = "none";

      document.getElementById("lobbyScreen").style.display = "none";
      document.getElementById("gameArenaScreen").style.display = "none";
      document.getElementById("boardSelectorScreen").style.display = "block";

      updateSelectorHeaderStats();
      updateAddedBoardsSummary();
      renderRangeBoardsGrid();
      renderBoardPreview(null);

      const badge = document.getElementById("selectionTimerBadge");
      badge.innerText = formatTimerMMSS(selectionTimeLeft);

      selectionCountdownInterval = setInterval(() => {
        selectionTimeLeft -= 1;
        badge.innerText = formatTimerMMSS(selectionTimeLeft);
        if (selectionTimeLeft <= 0) {
          clearSelectionTimer();
          if (addedBoardNumbers.length > 0) {
            enterGameArenaFromSelector(true);
          } else {
            openLobby();
          }
        }
      }, 1000);
    }

    function updateSelectorHeaderStats() {
      document.getElementById("selWalletVal").innerText = userBalance.toFixed(2);
      document.getElementById("selBonusVal").innerText = userBonus.toFixed(0);
      document.getElementById("selActiveBoardLabel").innerText = previewBoardNumber ? `${previewBoardNumber}` : "-";
      document.getElementById("selBoardsCountVal").innerText = `${addedBoardNumbers.length}/${CONFIG.maxSelectableBoards}`;
    }

    function switchBoardRange(start, end) {
      rangeStart = start;
      rangeEnd = end;
      document.getElementById("rangeBtn1_100").classList.toggle("active", start === 1);
      document.getElementById("rangeBtn101_200").classList.toggle("active", start === 101);

      if (previewBoardNumber !== null && (previewBoardNumber < start || previewBoardNumber > end)) {
        previewBoardNumber = null;
      }
      renderRangeBoardsGrid();
      renderBoardPreview(previewBoardNumber);
      updateSelectorHeaderStats();
    }

    function renderRangeBoardsGrid() {
      const grid = document.getElementById("boardsRangeGrid");
      let html = "";
      for (let b = rangeStart; b <= rangeEnd; b++) {
        const isPreview = previewBoardNumber === b;
        const isAdded = addedBoardNumbers.includes(b);
        const cls = [
          "board-num-btn",
          isPreview ? "previewing" : "",
          isAdded ? "selected-board" : ""
        ].filter(Boolean).join(" ");

        html += `<button class="${cls}" onclick="onClickBoardNumber(${b})">${b}</button>`;
      }
      grid.innerHTML = html;
    }

    function onClickBoardNumber(boardNum) {
      const existingIdx = addedBoardNumbers.indexOf(boardNum);
      if (existingIdx !== -1) {
        addedBoardNumbers.splice(existingIdx, 1);
        previewBoardNumber = addedBoardNumbers.length > 0 ? addedBoardNumbers[addedBoardNumbers.length - 1] : null;
        showSelectorToast(`Removed Board ${boardNum} from Selected Boards`, "info");
      } else {
        if (addedBoardNumbers.length >= CONFIG.maxSelectableBoards) {
          previewBoardNumber = boardNum;
          showSelectorToast(`Maximum ${CONFIG.maxSelectableBoards} boards allowed`, "warn");
        } else {
          addedBoardNumbers.push(boardNum);
          previewBoardNumber = boardNum;
          showSelectorToast(`Board ${boardNum} added to Selected Boards (${addedBoardNumbers.length})`, "success");
        }
      }

      renderBoardPreview(previewBoardNumber);
      updateSelectorHeaderStats();
      updateAddedBoardsSummary();
      renderRangeBoardsGrid();
    }

    function renderBoardPreview(boardNum) {
      const emptyMsg = document.getElementById("emptyPreviewMsg");
      const populatedBox = document.getElementById("populatedPreviewContent");

      if (!boardNum) {
        emptyMsg.style.display = "block";
        populatedBox.style.display = "none";
        return;
      }

      emptyMsg.style.display = "none";
      populatedBox.style.display = "block";
      document.getElementById("previewBoardTitle").innerText = `Board Preview: Board ${boardNum}`;

      const matrix = getBoardCardMatrix(boardNum);
      const gridEl = document.getElementById("miniBoardPreviewGrid");
      let html = "";
      for (let r = 0; r < 5; r++) {
        for (let c = 0; c < 5; c++) {
          const val = matrix[r][c];
          if (val === 0) {
            html += `<div class="mini-cell free-mini">FREE</div>`;
          } else {
            html += `<div class="mini-cell">${val}</div>`;
          }
        }
      }
      gridEl.innerHTML = html;
    }

    function enterGameArenaFromSelector(autoStartCalling = false) {
      if (addedBoardNumbers.length === 0) {
        showSelectorToast("Please tap at least one board number first!", "warn");
        return;
      }

      clearSelectionTimer();
      gameBoardsList = [...addedBoardNumbers];

      document.getElementById("boardSelectorScreen").style.display = "none";
      document.getElementById("lobbyScreen").style.display = "none";
      document.getElementById("gameArenaScreen").style.display = "block";

      resetGameRound(gameBoardsList);

      if (autoStartCalling) {
        announceGameStartIfNeeded();
        callNextNumber();
        if (!autoCallTimer) {
          autoCallTimer = setInterval(callNextNumber, CONFIG.autoCallSpeedMs);
          document.getElementById("autoCallBtn").innerText = "Pause";
        }
      }
    }

    function renderRecentCallsStrip() {
      const strip = document.getElementById("recentCallsStrip");
      const lastFive = calledNumbers.slice(-5);
      strip.innerHTML = lastFive.map(n => {
        const l = getBingoLetter(n);
        const isLatest = n === latestCalledNumber;
        return `<span class="mini-call-pill ${isLatest ? "latest-pill" : ""}">${l}-${n}</span>`;
      }).join("");
    }

    function renderStackedSelectedBoards() {
      const container = document.getElementById("stackedSelectedBoardsContainer");
      container.innerHTML = "";

      gameBoardsList.forEach(boardNum => {
        const isLost = eliminatedBoardsInRound.includes(boardNum);
        const isClaimed = claimedBoardsInRound.includes(boardNum);

        const matrix = getBoardCardMatrix(boardNum);
        const cardBox = document.createElement("div");
        cardBox.className = "player-card-item" + (isLost ? " lost-board" : "") + (isClaimed ? " won-board" : "");
        cardBox.id = `board-box-${boardNum}`;

        const lettersRow = document.createElement("div");
        lettersRow.className = "bingo-letters";
        lettersRow.innerHTML = `
          <div class="letter b">B</div>
          <div class="letter i">I</div>
          <div class="letter n">N</div>
          <div class="letter g">G</div>
          <div class="letter o">O</div>
        `;
        cardBox.appendChild(lettersRow);

        const gridEl = document.createElement("div");
        gridEl.className = "card-grid";

        for (let r = 0; r < 5; r++) {
          for (let c = 0; c < 5; c++) {
            const cell = document.createElement("div");
            cell.className = "card-cell";
            cell.id = `b${boardNum}-r${r}-c${c}`;
            const val = matrix[r][c];
            if (val === 0) {
              cell.innerText = "*";
              cell.classList.add("free", "marked");
            } else {
              cell.innerText = val;
              if (autoMarkEnabled && calledNumbers.includes(val)) {
                cell.classList.add("marked");
                if (val === latestCalledNumber) {
                  cell.classList.add("latest-marked");
                }
              }
              cell.onclick = () => {
                if (isLost || roundEndedByWin || cell.classList.contains("free")) return;
                cell.classList.toggle("marked");
              };
            }
            gridEl.appendChild(cell);
          }
        }
        cardBox.appendChild(gridEl);

        const caption = document.createElement("div");
        caption.className = "board-num-caption";
        caption.innerText = isLost
          ? `ቦርድ ቀጥር ${boardNum} (LOST)`
          : isClaimed
          ? `ቦርድ ቀጥር ${boardNum} (WINNER)`
          : `ቦርድ ቀጥር ${boardNum}`;
        cardBox.appendChild(caption);

        const bingoBtn = document.createElement("button");
        bingoBtn.className = "btn-individual-bingo" + (isLost ? " lost-btn" : "") + (isClaimed ? " won-btn" : "");
        bingoBtn.id = `bingo-btn-${boardNum}`;
        bingoBtn.innerText = isLost
          ? `LOST - OUT (${boardNum})`
          : isClaimed
          ? `WON BINGO (${boardNum})`
          : `BINGO! (${boardNum})`;
        bingoBtn.disabled = isLost || isClaimed || roundEndedByWin;
        bingoBtn.onclick = () => claimBingoForBoard(boardNum);
        cardBox.appendChild(bingoBtn);

        container.appendChild(cardBox);
      });
    }

    function markBoardAsLost(boardNum) {
      if (!eliminatedBoardsInRound.includes(boardNum)) {
        eliminatedBoardsInRound.push(boardNum);
      }
      const box = document.getElementById(`board-box-${boardNum}`);
      if (box) box.classList.add("lost-board");

      const cap = box ? box.querySelector(".board-num-caption") : null;
      if (cap) cap.innerText = `ቦርድ ቀጥር ${boardNum} (LOST)`;

      const btn = document.getElementById(`bingo-btn-${boardNum}`);
      if (btn) {
        btn.classList.add("lost-btn");
        btn.innerText = `LOST - OUT (${boardNum})`;
        btn.disabled = true;
      }
    }

    function refreshAllBoardMarks() {
      if (!autoMarkEnabled) return;
      gameBoardsList.forEach(boardNum => {
        if (eliminatedBoardsInRound.includes(boardNum)) return;
        const matrix = getBoardCardMatrix(boardNum);
        for (let r = 0; r < 5; r++) {
          for (let c = 0; c < 5; c++) {
            const val = matrix[r][c];
            const cell = document.getElementById(`b${boardNum}-r${r}-c${c}`);
            if (cell && val !== 0) {
              cell.classList.remove("latest-marked");
              if (calledNumbers.includes(val)) {
                cell.classList.add("marked");
                if (val === latestCalledNumber) {
                  cell.classList.add("latest-marked");
                }
              }
            }
          }
        }
      });
    }

    function switchMainTab(tabName) {
      ["game", "scores", "history", "wallet", "profile"].forEach(t => {
        document.getElementById("tab-" + t).style.display = t === tabName ? "block" : "none";
        document.getElementById("nav-" + t).classList.toggle("active", t === tabName);
      });

      if (tabName === "game") {
        renderLobby();
        updatePrizePool();
      } else if (tabName === "scores") {
        renderScoresTab();
      } else if (tabName === "history") {
        renderHistoryTab();
      } else if (tabName === "wallet") {
        renderWalletTab();
      } else if (tabName === "profile") {
        renderProfileTab();
      }
    }

    function setScorePeriod(period) {
      currentScorePeriod = period;
      ["today", "week", "month"].forEach(p => {
        document.getElementById("period-" + p).classList.toggle("active", p === period);
      });
      renderScoresTab();
    }

    function renderScoresTab() {
      const list = SCOREBOARD_DATA[currentScorePeriod] || SCOREBOARD_DATA.today;
      document.getElementById("topPlayersTitle").innerText = `Top Players (${list.length + 20})`;
      const container = document.getElementById("scoresListContainer");
      container.innerHTML = list.map(p => `
        <div class="player-rank-card">
          <div class="player-rank-left">
            <div class="avatar-circle" style="background:${p.color};">${p.initials}</div>
            <div>
              <div class="rank-name">${p.name}</div>
              <div class="rank-phone">${p.phone}</div>
            </div>
          </div>
          <div class="rank-score">${p.score}</div>
        </div>
      `).join("");
    }

    function setHistoryMode(mode) {
      currentHistoryMode = mode;
      document.getElementById("histModeRecent").classList.toggle("active", mode === "recent");
      document.getElementById("histModeMine").classList.toggle("active", mode === "mine");
      document.getElementById("myGamesFilters").style.display = mode === "mine" ? "block" : "none";
      document.getElementById("recentGamesFilters").style.display = mode === "recent" ? "block" : "none";
      renderHistoryTab();
    }

    function setMyHistoryFilter(filter) {
      currentMyFilter = filter;
      document.getElementById("myFilterAll").className = "filter-pill-btn" + (filter === "all" ? " active-all" : "");
      document.getElementById("myFilterWins").className = "filter-pill-btn" + (filter === "win" ? " active-win" : "");
      document.getElementById("myFilterLosses").className = "filter-pill-btn" + (filter === "loss" ? " active-loss" : "");
      renderHistoryTab();
    }

    function setRecentStakeFilter(stake) {
      currentRecentStake = stake;
      [10, 20, 50, 100].forEach(s => {
        document.getElementById("stakeFilter" + s).className = "filter-pill-btn" + (s === stake ? " active-stake" : "");
      });
      renderHistoryTab();
    }

    function renderHistoryTab() {
      const container = document.getElementById("historyListContainer");

      if (currentHistoryMode === "mine") {
        const filtered = myHistoryItems.filter(item => {
          if (currentMyFilter === "all") return true;
          return item.type === currentMyFilter;
        });

        container.innerHTML = filtered.map(item => {
          const isWin = item.type === "win";
          return `
            <div class="history-card">
              <div class="history-left">
                <div class="status-icon-circle ${isWin ? "icon-win" : "icon-loss"}">
                  ${isWin ? "🏆" : "✕"}
                </div>
                <div>
                  <div class="hist-title">${isWin ? "Won" : "Lost"}</div>
                  <div class="hist-sub">Ref: ${item.ref}</div>
                </div>
              </div>
              <div class="history-right">
                <div>📅 ${item.date}</div>
                <div>🕒 ${item.time}</div>
                <div class="${isWin ? "hist-amt-win-pill" : "hist-amt-loss"}">${item.amountText}</div>
              </div>
            </div>
          `;
        }).join("") || `<div style="text-align:center; padding:20px; opacity:0.85;">No records found.</div>`;
      } else {
        const query = (document.getElementById("historySearchInput").value || "").trim().toLowerCase();
        const filtered = recentGamesItems.filter(g => {
          const stakeMatch = g.stake === currentRecentStake;
          const searchMatch = !query || g.gameNo.toLowerCase().includes(query) || g.refs.toLowerCase().includes(query);
          return stakeMatch && searchMatch;
        });

        container.innerHTML = filtered.map(g => `
          <div class="history-card">
            <div class="history-left">
              <div class="status-icon-circle icon-win">🏆</div>
              <div>
                <div class="hist-title">👤 ${g.player}</div>
                <div class="hist-sub">
                  Refs: ${g.refs}<br>
                  Board ${g.board}<br>
                  ${g.calls} calls
                </div>
              </div>
            </div>
            <div class="history-right">
              <div>📅 ${g.date}</div>
              <div>🕒 ${g.time}</div>
              <div class="hist-amt-win-pill">${g.prize}</div>
            </div>
          </div>
        `).join("") || `<div style="text-align:center; padding:20px; opacity:0.85;">No recent games for ${currentRecentStake} Birr.</div>`;
      }
    }

    function setWalletSubTab(sub) {
      currentWalletSubTab = sub;
      document.getElementById("walletSubBalance").classList.toggle("active", sub === "balance");
      document.getElementById("walletSubHistory").classList.toggle("active", sub === "history");
      document.getElementById("walletBalanceView").style.display = sub === "balance" ? "block" : "none";
      document.getElementById("walletHistoryView").style.display = sub === "history" ? "block" : "none";
      renderWalletTab();
    }

    function setTxFilter(filter) {
      currentTxFilter = filter;
      ["deposits", "withdrawals", "transfers", "others"].forEach(f => {
        const el = document.getElementById("txFilter" + f.charAt(0).toUpperCase() + f.slice(1));
        if (el) el.className = "filter-pill-btn" + (f === filter ? " active-all" : "");
      });
      renderWalletTab();
    }

    function convertCoinsToBalance() {
      if (userCoins <= 0) {
        alert("No coins available to convert.");
        return;
      }
      const addedBirr = userCoins * 0.5;
      userBalance += addedBirr;
      const refId = "CNV" + Math.floor(1000 + Math.random() * 9000);
      walletTransactions.unshift({
        category: "others",
        title: `Convert (${refId})`,
        date: new Date().toLocaleString(),
        amountStr: `+${addedBirr.toFixed(2)} Birr`,
        balAfter: `${userBalance.toFixed(2)} Birr`,
        status: "Completed"
      });
      userCoins = 0;
      renderWalletTab();
      renderLobby();
    }

    function renderWalletTab() {
      document.getElementById("walletPhoneText").innerText = TELEBIRR_DEPOSIT_PHONE;
      document.getElementById("walletMainBalance").innerText = `${userBalance.toFixed(2)} Birr`;
      document.getElementById("walletBonusBalance").innerText = `${userBonus.toFixed(0)}`;
      document.getElementById("walletCoinsBalance").innerText = `${userCoins}`;

      const recentBox = document.getElementById("walletRecentTxContainer");
      recentBox.innerHTML = walletTransactions.slice(0, 4).map(tx => {
        const isPos = tx.amountStr.startsWith("+");
        return `
          <div class="tx-card">
            <div>
              <div class="tx-title">${tx.title}</div>
              <div class="tx-date">${tx.date}</div>
            </div>
            <div>
              <div class="${isPos ? "tx-amt-win" : "tx-amt-loss"}">${tx.amountStr}</div>
              <div class="tx-status-pill">${tx.status}</div>
            </div>
          </div>
        `;
      }).join("");

      const fullBox = document.getElementById("walletFullTxContainer");
      const filteredTx = walletTransactions.filter(t => t.category === currentTxFilter);
      fullBox.innerHTML = filteredTx.map(tx => {
        const isPos = tx.amountStr.startsWith("+");
        return `
          <div class="tx-card">
            <div>
              <div class="tx-title">${tx.title}</div>
              <div class="tx-date">${tx.date} • Balance: ${tx.balAfter}</div>
            </div>
            <div>
              <div class="${isPos ? "tx-amt-win" : "tx-amt-loss"}">${tx.amountStr}</div>
              <div class="tx-status-pill">${tx.status}</div>
            </div>
          </div>
        `;
      }).join("") || `<div style="text-align:center; padding:20px; opacity:0.85;">No ${currentTxFilter} records found.</div>`;
    }

    function renderProfileTab() {
      document.getElementById("profileBalanceVal").innerText = `${userBalance.toFixed(2)} Birr`;
      document.getElementById("profileBonusVal").innerText = `${userBonus.toFixed(0)}`;
      document.getElementById("profileCoinsVal").innerText = `${userCoins}`;
      document.getElementById("profileWinsVal").innerText = `${gamesWonCount}`;
      document.getElementById("profileSoundToggle").classList.toggle("on", soundEnabled);
      document.getElementById("profileDarkToggle").classList.toggle("on", darkModeEnabled);
    }

    function toggleDarkMode() {
      darkModeEnabled = !darkModeEnabled;
      document.body.style.filter = darkModeEnabled ? "brightness(0.88) contrast(1.05)" : "none";
      renderProfileTab();
    }

    function inviteFriends() {
      const text = "Join Amigos Bingo on Telegram and play Bingo!";
      if (navigator.share) {
        navigator.share({ title: "Amigos Bingo", text: text }).catch(() => {});
      } else {
        alert(text);
      }
    }

    function renderLobby() {
      document.getElementById("lobbyBonus").innerText = userBonus.toFixed(2);
      document.getElementById("lobbyBalance").innerText = userBalance.toFixed(2);

      const bingoEl = document.getElementById("bingoGamesList");
      bingoEl.innerHTML = LOBBY_BINGO_ROOMS.map(room => {
        if (room.isDemo) {
          return `
            <div class="game-row-card">
              <div class="game-row-main">
                <div class="bet-box">
                  <strong>${room.label}</strong>
                  <small>${room.unit}</small>
                </div>
                <div class="win-players-box">
                  <div class="win-amt" style="font-size:15px;">▷ Practice Mode</div>
                  <div class="players-sub">No real money</div>
                </div>
                <div class="status-join-box">
                  <span class="pill-open">OPEN</span>
                  <button class="btn-try" onclick="selectRoom(0, true)">TRY</button>
                </div>
              </div>
            </div>
          `;
        }

        const pct = Math.min(100, Math.round((room.jp / room.jpMax) * 100));
        return `
          <div class="game-row-card">
            <div class="game-row-main">
              <div class="bet-box">
                <strong>${room.label}</strong>
                <small>${room.unit}</small>
              </div>
              <div class="win-players-box">
                <div class="win-amt">🏆 ${room.win}</div>
                <div class="players-sub">${room.players} players</div>
              </div>
              <div class="status-join-box">
                <div class="status-stack">
                  <span class="pill-active">ACTIVE ${room.active}</span>
                  <span class="status-ready">${room.status}</span>
                </div>
                <button class="btn-join" onclick="selectRoom(${room.stake}, false)">JOIN</button>
              </div>
            </div>
            <div class="jackpot-wrap">
              <div class="jackpot-track">
                <div class="jackpot-fill" style="width:${pct}%;"></div>
              </div>
              <div class="jackpot-label">JACKPOT ${room.jp} / ${room.jpMax}</div>
            </div>
          </div>
        `;
      }).join("");

      const spinEl = document.getElementById("spinGamesList");
      spinEl.innerHTML = LOBBY_SPIN_ROOMS.map(room => `
        <div class="game-row-card">
          <div class="game-row-main">
            <div class="bet-box">
              <strong>${room.label}</strong>
              <small>${room.unit}</small>
            </div>
            <div class="win-players-box">
              <div class="win-amt">🏆 ${room.win}</div>
              <div class="players-sub">${room.players} players</div>
            </div>
            <div class="status-join-box">
              <div class="status-stack">
                <span class="pill-active">ACTIVE ${room.active}</span>
                <span class="status-ready">${room.status}</span>
              </div>
              <button class="btn-join spin-btn" onclick="selectRoom(${room.stake}, false)">JOIN</button>
            </div>
          </div>
        </div>
      `).join("");
    }

    function openLobby() {
      stopAutoCall();
      clearSelectionTimer();
      document.getElementById("resultModal").style.display = "none";
      document.getElementById("boardSelectorScreen").style.display = "none";
      document.getElementById("gameArenaScreen").style.display = "none";
      document.getElementById("lobbyScreen").style.display = "block";
      renderLobby();
    }

    function selectRoom(stake, isDemo) {
      CONFIG.stakeAmount = isDemo ? 0 : stake;
      CONFIG.isDemo = isDemo;
      updatePrizePool();
      startBoardSelectionPhase();
    }

    function ensureAudioContext() {
      if (!soundEnabled) return null;
      try {
        const AudioContextClass = window.AudioContext || window.webkitAudioContext;
        if (!AudioContextClass) return null;
        if (!audioCtx) audioCtx = new AudioContextClass();
        if (audioCtx.state === "suspended") audioCtx.resume();
        return audioCtx;
      } catch (e) {
        return null;
      }
    }

    function playChime(type = "call") {
      if (!soundEnabled) return;
      const ctx = ensureAudioContext();
      if (!ctx) return;

      try {
        const now = ctx.currentTime;
        const notes = type === "start"
          ? [523.25, 659.25, 783.99]
          : type === "win"
          ? [587.33, 783.99, 1046.50]
          : type === "error"
          ? [330.00, 220.00]
          : [659.25, 880.00];

        notes.forEach((freq, idx) => {
          const osc = ctx.createOscillator();
          const gain = ctx.createGain();
          osc.type = "triangle";
          osc.frequency.setValueAtTime(freq, now + idx * 0.09);

          gain.gain.setValueAtTime(0.001, now + idx * 0.09);
          gain.gain.exponentialRampToValueAtTime(0.08, now + idx * 0.09 + 0.02);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + idx * 0.09 + 0.18);

          osc.connect(gain);
          gain.connect(ctx.destination);
          osc.start(now + idx * 0.09);
          osc.stop(now + idx * 0.09 + 0.2);
        });
      } catch (e) {}
    }

    function playCustomOrFallback(key, fallbackText, toneType = "call") {
      if (!soundEnabled) return;
      playChime(toneType);

      if (CONFIG.useCustomAudioFiles) {
        const filePath = `${CONFIG.audioFolder}/${key}.${CONFIG.audioExt}`;
        const audio = new Audio(filePath);
        audio.play().catch(() => speakFallback(fallbackText));
        return;
      }

      speakFallback(fallbackText);
    }

    function speakFallback(text) {
      try {
        if ("speechSynthesis" in window) {
          window.speechSynthesis.cancel();
          const utter = new SpeechSynthesisUtterance(text);
          utter.lang = "en-US";
          utter.rate = 0.95;
          utter.pitch = 1.0;
          utter.volume = 1.0;
          window.speechSynthesis.speak(utter);
        }
      } catch (e) {}
    }

    function toggleSound() {
      soundEnabled = !soundEnabled;
      const shortEl = document.getElementById("statusSoundShort");
      if (shortEl) shortEl.innerText = soundEnabled ? "ON" : "OFF";
      const pToggle = document.getElementById("profileSoundToggle");
      if (pToggle) pToggle.classList.toggle("on", soundEnabled);

      if (!soundEnabled && "speechSynthesis" in window) {
        window.speechSynthesis.cancel();
      } else if (soundEnabled) {
        ensureAudioContext();
        playCustomOrFallback("sound_on", "Sound enabled", "call");
      }
    }

    function announceGameStartIfNeeded() {
      if (!gameStartedAnnounced) {
        gameStartedAnnounced = true;
        playCustomOrFallback("start", "Game started", "start");
      }
    }

    function getDerashPool() {
      return CONFIG.playersCount * CONFIG.stakeAmount * CONFIG.derashPercent;
    }

    function getBonusPool() {
      return CONFIG.playersCount * CONFIG.stakeAmount * CONFIG.bonusPercent;
    }

    function updatePrizePool() {
      document.getElementById("derashDisplay").innerText = getDerashPool().toFixed(1) + " ETB";
      document.getElementById("bonusDisplay").innerText = getBonusPool().toFixed(1) + " ETB";
      document.getElementById("playersDisplay").innerText = CONFIG.playersCount;
      document.getElementById("stakeDisplay").innerText = CONFIG.isDemo ? "DEMO" : CONFIG.stakeAmount;
    }

    function render75Board() {
      const container = document.getElementById("board75");
      container.innerHTML = "";
      for (let row = 1; row <= 15; row++) {
        for (let col = 0; col < 5; col++) {
          const num = row + col * 15;
          const div = document.createElement("div");
          div.className = "num-cell";
          div.id = "cell-" + num;
          div.innerText = num;
          container.appendChild(div);
        }
      }
    }

    function updateBoardColors() {
      document.querySelectorAll(".num-cell").forEach(cell => {
        cell.classList.remove("latest-called");
      });

      calledNumbers.forEach(num => {
        const cell = document.getElementById("cell-" + num);
        if (cell) {
          cell.classList.add("called");
          if (num === latestCalledNumber) {
            cell.classList.add("latest-called");
          }
        }
      });

      renderRecentCallsStrip();
      refreshAllBoardMarks();
    }

    function getBingoLetter(num) {
      if (num <= 15) return "B";
      if (num <= 30) return "I";
      if (num <= 45) return "N";
      if (num <= 60) return "G";
      return "O";
    }

    function toggleAutoCall() {
      if (roundEndedByWin) return;
      ensureAudioContext();
      const btn = document.getElementById("autoCallBtn");
      if (autoCallTimer) {
        clearInterval(autoCallTimer);
        autoCallTimer = null;
        btn.innerText = "Auto Call";
        document.getElementById("callStatusBanner").innerText = "Count Down • Paused";
      } else {
        const wasFirstStart = !gameStartedAnnounced;
        announceGameStartIfNeeded();
        if (wasFirstStart && calledNumbers.length === 0) {
          setTimeout(() => {
            if (autoCallTimer && !roundEndedByWin) callNextNumber();
          }, 1400);
        }
        autoCallTimer = setInterval(callNextNumber, CONFIG.autoCallSpeedMs);
        btn.innerText = "Pause";
        document.getElementById("callStatusBanner").innerText = "Count Down • Started";
      }
    }

    function stopAutoCall() {
      if (autoCallTimer) {
        clearInterval(autoCallTimer);
        autoCallTimer = null;
      }
      document.getElementById("autoCallBtn").innerText = "Auto Call";
    }

    function startNewGameNow() {
      startBoardSelectionPhase();
    }

    function callNextNumber() {
      if (roundEndedByWin) {
        stopAutoCall();
        return;
      }
      ensureAudioContext();
      announceGameStartIfNeeded();

      if (calledNumbers.length >= 75) {
        stopAutoCall();
        openModal(
          false,
          "ROUND FINISHED!",
          formatWinnersTelegramSummary(),
          "All 75 numbers have been called."
        );
        return;
      }

      const remaining = allNumbers.filter(n => !calledNumbers.includes(n));
      const picked = remaining[Math.floor(Math.random() * remaining.length)];
      calledNumbers.push(picked);
      latestCalledNumber = picked;

      const letter = getBingoLetter(picked);
      const formattedCall = letter + "-" + picked;

      document.getElementById("currentBall").innerText = formattedCall;
      document.getElementById("callStatusBanner").innerText = "Count Down • Started";
      document.getElementById("callCount").innerText = calledNumbers.length;

      updateBoardColors();
      playCustomOrFallback(picked, `${LETTER_WORDS[letter]} ${picked}`, "call");
    }

    function isMatrixCellCalled(matrix, r, c) {
      const val = matrix[r][c];
      return val === 0 || calledNumbers.includes(val);
    }

    function validateMatrixWin(matrix) {
      for (let r = 0; r < 5; r++) {
        if ([0, 1, 2, 3, 4].every(c => isMatrixCellCalled(matrix, r, c))) {
          return { valid: true, pattern: `Row ${r + 1}`, coords: [0, 1, 2, 3, 4].map(c => [r, c]) };
        }
      }

      for (let c = 0; c < 5; c++) {
        if ([0, 1, 2, 3, 4].every(r => isMatrixCellCalled(matrix, r, c))) {
          return { valid: true, pattern: `Column ${c + 1}`, coords: [0, 1, 2, 3, 4].map(r => [r, c]) };
        }
      }

      if ([0, 1, 2, 3, 4].every(i => isMatrixCellCalled(matrix, i, i))) {
        return { valid: true, pattern: "Diagonal", coords: [0, 1, 2, 3, 4].map(i => [i, i]) };
      }

      if ([0, 1, 2, 3, 4].every(i => isMatrixCellCalled(matrix, i, 4 - i))) {
        return { valid: true, pattern: "Diagonal", coords: [0, 1, 2, 3, 4].map(i => [i, 4 - i]) };
      }

      const corners = [[0, 0], [0, 4], [4, 0], [4, 4]];
      if (corners.every(([r, c]) => isMatrixCellCalled(matrix, r, c))) {
        return { valid: true, pattern: "Four Corners", coords: corners };
      }

      return { valid: false };
    }

    // Sort winners strictly by fastest tap timestamp (tapTimeMs ascending) and split by percentage
    function recalculateWinnerPayouts() {
      winners.sort((a, b) => a.tapTimeMs - b.tapTimeMs);

      const derashPool = getDerashPool();
      const bonusPool = getBonusPool();
      const count = winners.length;

      if (count === 0) return;

      if (count === 1) {
        winners[0].sharePercent = 1.0;
      } else {
        let assigned = [];
        let usedSum = 0;
        for (let i = 0; i < count; i++) {
          let share = CONFIG.multiWinnerSplits[i] !== undefined ? CONFIG.multiWinnerSplits[i] : 0.05;
          assigned.push(share);
          usedSum += share;
        }
        assigned = assigned.map(s => s / usedSum);
        for (let i = 0; i < count; i++) {
          winners[i].sharePercent = assigned[i];
        }
      }

      winners.forEach((w, idx) => {
        w.rank = idx + 1;
        w.derashWon = (derashPool * w.sharePercent).toFixed(2);
        w.bonusWon = (bonusPool * w.sharePercent).toFixed(2);
      });

      renderWinnersList();
    }

    function formatWinnersTelegramSummary() {
      if (winners.length === 0) return "No winners yet.";
      return winners.map((w, idx) =>
        `#${idx + 1} ${w.name} | ቦርድ ቀጥር ${w.boardNo} (${w.speedSec}s) | ${w.derashWon} ብር (${(w.sharePercent * 100).toFixed(0)}%)`
      ).join("\n");
    }

    function showAllWinnersSummaryModal() {
      stopAutoCall();
      openModal(
        false,
        `WINNERS (${winners.length})`,
        formatWinnersTelegramSummary(),
        "ብቅደም ሰዓብ ፍጥነት ዝጠወቑ (#1, #2, #3...) ኩሎም ተዘርዚሮም ኣለዉ።"
      );
    }

    function renderWinnersList() {
      const box = document.getElementById("winnersList");
      if (winners.length === 0) {
        box.innerHTML = `<div style="opacity:0.8;">No winners yet. ዝቀደመ ቀዳማይ ብዙሕ ፐርሰንት ይወስድ።</div>`;
        return;
      }

      box.innerHTML = winners.map((w, idx) => {
        const rankClass = idx === 0 ? "rank-1" : idx === 1 ? "rank-2" : idx === 2 ? "rank-3" : "";
        return `
          <div class="winner-item ${rankClass}">
            <div>
              <strong>#${idx + 1} • ${w.name}</strong> (${(w.sharePercent * 100).toFixed(0)}%)<br>
              <span style="color:#ffeaa7; font-weight:bold; font-size:12px;">ቦርድ ቀጥር ${w.boardNo}</span>
              <span style="opacity:0.85; font-size:11px;"> • ${w.speedSec}s • ${w.pattern} • Call #${w.callIndex}</span>
            </div>
            <div style="text-align:right; color:#ffeaa7; font-weight:bold;">
              ${w.derashWon} ብር<br>
              <span style="color:#55efc4; font-size:11px;">+${w.bonusWon} Bonus</span>
            </div>
          </div>
        `;
      }).join("");
    }

    function recordWinnerEntry({ playerName, boardNo, pattern, callIndex, tapTimeMs }) {
      const speedSec = Math.max(0.1, ((tapTimeMs - roundStartTimeMs) / 1000)).toFixed(1);
      winners.push({
        name: playerName,
        boardNo: boardNo,
        pattern: pattern,
        callIndex: callIndex,
        tapTimeMs: tapTimeMs,
        speedSec: speedSec,
        sharePercent: 1,
        derashWon: "0.00",
        bonusWon: "0.00"
      });
      recalculateWinnerPayouts();
      sendWinnersToTelegram(winners);
      return winners.find(w => w.boardNo === boardNo && w.tapTimeMs === tapTimeMs);
    }

    function disableAllRoundBingoButtons() {
      gameBoardsList.forEach(b => {
        const btn = document.getElementById(`bingo-btn-${b}`);
        if (btn && !claimedBoardsInRound.includes(b)) {
          btn.disabled = true;
        }
      });
    }

    function claimBingoForBoard(boardNum) {
      ensureAudioContext();
      if (roundEndedByWin) return;
      if (eliminatedBoardsInRound.includes(boardNum)) return;
      if (claimedBoardsInRound.includes(boardNum)) return;

      const tapTimeMs = Date.now();
      const matrix = getBoardCardMatrix(boardNum);
      const check = validateMatrixWin(matrix);
      const refCode = "AG" + Math.floor(1000 + Math.random() * 9000);
      const nowObj = new Date();
      const dateStr = nowObj.toLocaleDateString("en-US");
      const timeStr = nowObj.toLocaleTimeString("en-US", { hour: "2-digit", minute: "2-digit" });

      if (check.valid) {
        // End the round immediately when BINGO is validly claimed
        roundEndedByWin = true;
        stopAutoCall();
        document.getElementById("callStatusBanner").innerText = "Game Over • Winner Declared";

        claimedBoardsInRound.push(boardNum);
        const btn = document.getElementById(`bingo-btn-${boardNum}`);
        if (btn) {
          btn.disabled = true;
          btn.classList.add("won-btn");
          btn.innerText = `WON BINGO (${boardNum})`;
        }
        const box = document.getElementById(`board-box-${boardNum}`);
        if (box) box.classList.add("won-board");
        const cap = box ? box.querySelector(".board-num-caption") : null;
        if (cap) cap.innerText = `ቦርድ ቀጥር ${boardNum} (WINNER)`;

        check.coords.forEach(([r, c]) => {
          const el = document.getElementById(`b${boardNum}-r${r}-c${c}`);
          if (el) el.classList.add("win-highlight");
        });

        disableAllRoundBingoButtons();

        const playerName = getCurrentPlayerName();
        const entry = recordWinnerEntry({
          playerName: playerName,
          boardNo: boardNum,
          pattern: check.pattern,
          callIndex: calledNumbers.length,
          tapTimeMs: tapTimeMs
        });

        if (!CONFIG.isDemo && entry) {
          userBalance += parseFloat(entry.derashWon);
          userBonus += parseFloat(entry.bonusWon);
          userCoins += 2;
          gamesWonCount += 1;

          myHistoryItems.unshift({
            type: "win",
            ref: refCode,
            date: dateStr,
            time: timeStr,
            amountText: `${entry.derashWon}birr`
          });

          recentGamesItems.unshift({
            stake: CONFIG.stakeAmount || 10,
            gameNo: String(1100 + Math.floor(Math.random() * 90)),
            player: `${playerName} #${entry.rank}`,
            refs: refCode,
            board: `#${boardNum}`,
            calls: calledNumbers.length,
            date: dateStr,
            time: timeStr,
            prize: `${entry.derashWon} birr`
          });

          walletTransactions.unshift({
            category: "others",
            title: `Bingo Win #${entry.rank} ቦርድ ቀጥር ${boardNum} (${refCode})`,
            date: `${dateStr} ${timeStr}`,
            amountStr: `+${entry.derashWon} Birr`,
            balAfter: `${userBalance.toFixed(2)} Birr`,
            status: "Completed"
          });
        }

        playCustomOrFallback("win", `Winner on board ${boardNum}! Game finished.`, "win");

        openModal(
          false,
          `GAME OVER • WINNERS (${winners.length})`,
          formatWinnersTelegramSummary(),
          "ዝተዓወተ ጠቅ ስለዝበለ ጸወታ ተወዲኡ ኣሎ።"
        );
      } else {
        markBoardAsLost(boardNum);

        if (!CONFIG.isDemo && CONFIG.stakeAmount > 0) {
          userBalance = Math.max(0, userBalance - CONFIG.stakeAmount);
          myHistoryItems.unshift({
            type: "loss",
            ref: refCode,
            date: dateStr,
            time: timeStr,
            amountText: `${CONFIG.stakeAmount}birr`
          });
          walletTransactions.unshift({
            category: "others",
            title: `ቦርድ ቀጥር ${boardNum} Lost (${refCode})`,
            date: `${dateStr} ${timeStr}`,
            amountStr: `-${CONFIG.stakeAmount.toFixed(2)} Birr`,
            balAfter: `${userBalance.toFixed(2)} Birr`,
            status: "Completed"
          });
        }

        playCustomOrFallback("invalid", `Board ${boardNum} lost and is out!`, "error");

        const remainingBoardsCount = gameBoardsList.filter(b => !eliminatedBoardsInRound.includes(b)).length;
        if (remainingBoardsCount === 0) {
          stopAutoCall();
          openModal(
            true,
            "ALL BOARDS LOST!",
            `ቦርድ ቀጥር ${boardNum} was eliminated on false BINGO.`,
            "No active boards remaining in this round."
          );
        }
      }
    }

    function openModal(isInvalid, title, line1, line2) {
      const box = document.getElementById("resultBox");
      box.className = isInvalid ? "modal-content invalid" : "modal-content";
      document.getElementById("modalTitle").innerText = title;
      document.getElementById("modalLine1").innerText = line1;
      document.getElementById("modalLine2").innerText = line2;
      document.getElementById("resultModal").style.display = "flex";
    }

    function resetGameRound(boardsArr = gameBoardsList) {
      stopAutoCall();
      roundEndedByWin = false;
      gameStartedAnnounced = false;
      roundStartTimeMs = Date.now();
      claimedBoardsInRound = [];
      eliminatedBoardsInRound = [];
      winners = [];
      calledNumbers = [];
      latestCalledNumber = null;
      gameBoardsList = Array.isArray(boardsArr) && boardsArr.length > 0 ? [...boardsArr] : [];

      document.getElementById("currentBall").innerText = "--";
      document.getElementById("callStatusBanner").innerText = "Count Down • Started";
      document.getElementById("callCount").innerText = "0";
      document.getElementById("recentCallsStrip").innerHTML = "";
      document.getElementById("resultModal").style.display = "none";

      render75Board();
      renderStackedSelectedBoards();
      renderWinnersList();
    }

    renderLobby();
    updatePrizePool();
    render75Board();
    renderStackedSelectedBoards();
    renderWinnersList();
    renderScoresTab();
    renderHistoryTab();
    renderWalletTab();
    renderProfileTab();

    const urlDepositAmt = urlParams.get("telebirr_amount");
    const urlDepositPhone = urlParams.get("telebirr_phone") || TELEBIRR_DEPOSIT_PHONE;
    if (urlDepositAmt && urlDepositPhone === TELEBIRR_DEPOSIT_PHONE) {
      applyInstantTelebirrDeposit(urlDepositAmt, urlParams.get("ref"));
    }

    if (autoOpenFromUrl) {
      selectRoom(CONFIG.stakeAmount, CONFIG.isDemo);
    }
  </script>
</body>
</html>
