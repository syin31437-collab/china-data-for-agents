#!/usr/bin/env node
import { printItems, runActor } from './lib.js';

const ACTOR = 'alexsyin/guba-scraper';

// Typical cost: 2 stocks * (3 posts * $0.003 + 3 announcements * $0.001) + start ≈ $0.024
const INPUT = {
  stockCodes: ['600519', '000001'],
  mode: 'both',
  maxItems: 3,
  includeFullText: true,
  onlyNew: false,
};

const items = await runActor(ACTOR, INPUT);
printItems(items);
