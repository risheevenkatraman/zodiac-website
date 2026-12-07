'use client';
import type { ReactNode } from 'react';
import { useEffect, useRef } from 'react';

export default function Constellation({ house, children }: { house: string; children: ReactNode }) {
  const root = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const section = root.current;
    if (!section) return;
    const main = section.closest('main');
    if (!main) return;
    const media = matchMedia('(prefers-reduced-motion: reduce)');
    let timer: ReturnType<typeof setTimeout> | undefined;
    let frame = 0;
    let disposed = false;
    let started = false;
    const map = section.querySelector('.constellation-map');
    const finish = () => {
      section.classList.remove('is-forming');
      section.classList.remove('is-waiting');
      clearTimeout(timer);
      cancelAnimationFrame(frame);
    };
    const stars = section.querySelectorAll<HTMLElement | SVGElement>('.team-star-cluster');
    const play = () => {
      finish();
      if (media.matches || disposed) return;
      started = true;
      stars.forEach((star, index) => {
        const angle = (index * Math.PI * 2) / stars.length;
        // HTML layers use percentages equivalent to 320 SVG units at any size.
        star.style.setProperty('--star-x', `${((Math.cos(angle) * 320 * 100) / 900).toFixed(3)}%`);
        star.style.setProperty('--star-y', `${((Math.sin(angle) * 320 * 100) / 560).toFixed(3)}%`);
        star.style.setProperty('--star-delay', `${120 + (index % 4) * 30}ms`);
      });
      // CSS starts from backwards-filled keyframes; no forced layout is needed.
      frame = requestAnimationFrame(() => {
        section.classList.add('is-forming');
        timer = setTimeout(finish, 3400);
      });
    };
    const observer = new IntersectionObserver(
      (entries) => {
        if (!started && !media.matches && entries.some((entry) => entry.isIntersecting)) {
          play();
          observer.disconnect();
        }
      },
      { threshold: 0.2 },
    );
    const configure = () => {
      finish();
      observer.disconnect();
      started = false;
      if (!media.matches && map) {
        section.classList.add('is-waiting');
        observer.observe(map);
      }
    };
    document.fonts.ready.then(() => {
      if (!disposed) configure();
    });
    const highlight = (event: Event) => {
      const target =
        event.target instanceof Element ? event.target.closest<HTMLElement>('[data-player]') : null;
      const id = target?.dataset.player;
      for (const item of main.querySelectorAll<HTMLElement | SVGElement>('[data-player]')) {
        item.classList.toggle('is-active', Boolean(id) && item.dataset.player === id);
      }
      if (event.type === 'focusin' && target?.classList.contains('star-label')) finish();
    };
    const clear = () => {
      for (const item of main.querySelectorAll('.is-active')) item.classList.remove('is-active');
    };
    main.addEventListener('pointerover', highlight);
    main.addEventListener('focusin', highlight);
    main.addEventListener('pointerleave', clear);
    main.addEventListener('focusout', clear);
    media.addEventListener('change', configure);
    return () => {
      disposed = true;
      observer.disconnect();
      finish();
      clear();
      main.removeEventListener('pointerover', highlight);
      main.removeEventListener('focusin', highlight);
      main.removeEventListener('pointerleave', clear);
      main.removeEventListener('focusout', clear);
      media.removeEventListener('change', configure);
    };
  }, [house]);
  return (
    <section
      ref={root}
      className="team-constellation"
      data-house={house}
      aria-labelledby="constellation-heading"
    >
      {children}
    </section>
  );
}
