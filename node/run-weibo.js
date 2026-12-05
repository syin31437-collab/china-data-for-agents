#!/usr/bin/env node
import { printItems, runActor } from './lib.js';

const ACTOR = 'alexsyin/weibo-scraper';

// Typical cost: up to 8 posts * $0.003 ≈ $0.02 (no comments)
const INPUT = {
  searchQueries: ['华为'],
  maxPosts: 8,
  includeComments: false,
  fetchFullText: true,
  onlyNew: false,
};

const items = await runActor(ACTOR, INPUT);
printItems(items, { limit: 8 });
