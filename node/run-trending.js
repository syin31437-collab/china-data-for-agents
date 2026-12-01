#!/usr/bin/env node
import { printItems, runActor } from './lib.js';

const ACTOR = 'alexsyin/china-trending-topics';

// Typical cost: 10 topics * $0.001 + $0.00005 start ≈ $0.01
const INPUT = {
  platforms: ['weibo', 'baidu'],
  maxPerPlatform: 5,
  onlyNew: false,
};

const items = await runActor(ACTOR, INPUT);
printItems(items);
