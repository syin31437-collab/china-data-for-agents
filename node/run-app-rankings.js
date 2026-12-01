#!/usr/bin/env node
import { printItems, runActor } from './lib.js';

const ACTOR = 'alexsyin/china-app-rankings';

// Typical cost: 5 charts * 5 rows * $0.001 + $0.00005 start ≈ $0.025
const INPUT = {
  sources: ['apple', 'taptap', 'xiaomi'],
  appleCharts: ['free', 'grossing'],
  taptapCharts: ['hot', 'new'],
  xiaomiCategories: ['overall'],
  maxPerChart: 5,
  enrichDetails: false,
  trackRankChange: true,
  memoryName: 'examples-repo-demo',
  useProxy: 'never',
};

const items = await runActor(ACTOR, INPUT);
printItems(items);
