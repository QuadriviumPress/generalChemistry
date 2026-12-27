import { webPhoto } from './web-photos.mjs';

for (const name of ['sublimation', 'deposition']) {
  await webPhoto('images/replacements/iodine-' + name + '.jpg');
}
