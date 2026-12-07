import type { ContentData } from './types';
import { cache } from 'react';
import catalog from './page-catalog.cjs';
import site from '../data/site.json';
import announcement from '../data/announcement.json';
import events from '../data/events.json';
import players from '../data/players.json';
import staff from '../data/staff.json';
import teams from '../data/teams.json';
import pageMetadata from '../data/pages.json';

// Keep CMS imports typed and visible to Next's development file watcher.
const content: ContentData = {
  site,
  announcement,
  events,
  players,
  staff,
  teams,
  pages: pageMetadata,
};

export const readData = cache(
  <K extends keyof ContentData>(name: K): ContentData[K] => content[name],
);
const pages = cache(() => catalog.pageCatalog());
export const pageFiles = cache(() => pages().map((page) => page.file));
export const readPage = cache((file: string) => pages().find((page) => page.file === file) || null);
