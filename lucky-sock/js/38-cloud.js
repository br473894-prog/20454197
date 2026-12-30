'use strict';
/* ───────────────────────── A save that follows you ─────────────────────────
   Opened on claude.ai, the page can also keep the shop with the player's own account, so a game begun
   on a laptop carries on from a phone. Each player only ever sees their own row. Anywhere else there is
   no window.claude, and the save simply stays in this browser. */
const Cloud = {
  doc: null, next: null, busy: false,

  async init() {
    try {
      if (!window.claude || !claude.use) return; const at0 = (Store.read() || {}).at || 0;   /* what this device had when the page opened: playing on before the answer comes doesn't make an old shop the newest */
      const [user, db] = await Promise.all([claude.use('user'), claude.use('db')]); if (!user || !db) return; const id = await user.id(); if (!id) return;
      const doc = db.doc(`data/users/${id}/save`), snap = await doc.get(); if (!snap.exists && snap.metadata && snap.metadata.fromCache) return;   /* offline: we can't tell what is stored, so leave it alone */
      const d = snap.exists ? snap.data() : null; let far = null; try { far = d && d.s ? JSON.parse(d.s) : null; } catch (e) { }
      if (far && far.v && far.items && (far.at || 0) > at0 + 500) { const took = await Flow.found(far); this.doc = doc; if (!took) Store.save(); } else { this.doc = doc; const here = Store.read(); if (here && (!far || here.at > far.at)) this.push(here); }
    } catch (e) { this.doc = null; }
  },
  /* one write at a time, and only the newest */
  push(o) { if (!this.doc) return; this.next = o; if (!this.busy) this.flush(); },
  async flush() { this.busy = true; while (this.next) { const o = this.next; this.next = null; try { await this.doc.set({ at: o.at, day: o.day, s: JSON.stringify(o) }); } catch (e) { break; } await wait(1500); } this.busy = false; },
};
