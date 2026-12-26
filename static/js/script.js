document.addEventListener('DOMContentLoaded', () => {

    /* ── Navbar scroll ── */
    const navbar = document.getElementById('navbar');
    window.addEventListener('scroll', () => {
        navbar.classList.toggle('scrolled', window.pageYOffset > 50);
    });

    /* ── Mobile menu ── */
    const toggle = document.getElementById('mobile-menu-toggle');
    const navLinks = document.getElementById('nav-links');
    if (toggle) {
        toggle.addEventListener('click', () => {
            toggle.classList.toggle('active');
            navLinks.classList.toggle('active');
            document.body.style.overflow = navLinks.classList.contains('active') ? 'hidden' : '';
        });
        navLinks.querySelectorAll('a').forEach(a => {
            a.addEventListener('click', () => {
                toggle.classList.remove('active');
                navLinks.classList.remove('active');
                document.body.style.overflow = '';
            });
        });
    }

    /* ── Fade in on scroll ── */
    const fadeObs = new IntersectionObserver((entries) => {
        entries.forEach(e => {
            if (e.isIntersecting) {
                e.target.classList.add('visible');
                fadeObs.unobserve(e.target);
            }
        });
    }, { rootMargin: '0px 0px -50px 0px', threshold: 0.08 });

    document.querySelectorAll('.fade-in').forEach(el => fadeObs.observe(el));

    /* ── Staggered children ── */
    const staggerObs = new IntersectionObserver((entries) => {
        entries.forEach(e => {
            if (e.isIntersecting) {
                e.target.querySelectorAll('.fade-in').forEach((child, i) => {
                    setTimeout(() => child.classList.add('visible'), i * 100);
                });
                staggerObs.unobserve(e.target);
            }
        });
    }, { threshold: 0.08 });
    document.querySelectorAll('.projects-grid, .ai-projects-grid, .ideas-grid, .foundations-grid, .skills-row').forEach(g => staggerObs.observe(g));

    /* ── Active nav link ── */
    const sections = document.querySelectorAll('section[id]');
    const anchors = document.querySelectorAll('.nav-links a');
    function setActive() {
        const y = window.scrollY + 200;
        sections.forEach(s => {
            if (y >= s.offsetTop && y < s.offsetTop + s.offsetHeight) {
                anchors.forEach(a => {
                    a.classList.toggle('active', a.getAttribute('href') === '#' + s.id);
                });
            }
        });
    }
    window.addEventListener('scroll', setActive);

    /* ── GitHub Stats ── */
    fetch('/api/stats')
        .then(r => r.json())
        .then(d => {
            countUp('stat-commits', parseInt(d.commits) || 100, String(d.commits).includes('+') ? '+' : '');
            countUp('stat-repos', parseInt(d.repositories) || 0);
            document.getElementById('stat-loc').textContent = d.lines_of_code;
            countUp('stat-days', parseInt(d.active_days) || 0);
        })
        .catch(() => {
            document.getElementById('stat-commits').textContent = '328+';
            document.getElementById('stat-repos').textContent = '22';
            document.getElementById('stat-loc').textContent = '12k+';
            document.getElementById('stat-days').textContent = '461';
        });

    function countUp(id, end, suffix = '') {
        const el = document.getElementById(id);
        if (!el) return;
        const obs = new IntersectionObserver(entries => {
            entries.forEach(e => {
                if (e.isIntersecting) {
                    let start = null;
                    const dur = 1400;
                    function step(ts) {
                        if (!start) start = ts;
                        const p = Math.min((ts - start) / dur, 1);
                        const ease = 1 - Math.pow(1 - p, 3);
                        el.textContent = Math.floor(ease * end) + suffix;
                        if (p < 1) requestAnimationFrame(step);
                        else el.textContent = end + suffix;
                    }
                    requestAnimationFrame(step);
                    obs.unobserve(e.target);
                }
            });
        }, { threshold: 0.5 });
        obs.observe(el);
    }

    /* ── Flagship experiment tabs ── */
    const expTabs = document.querySelectorAll('.exp-tab');
    const expPanels = document.querySelectorAll('.exp-panel');
    expTabs.forEach(tab => {
        tab.addEventListener('click', () => {
            const target = tab.dataset.exp;
            expTabs.forEach(t => {
                const isActive = t === tab;
                t.classList.toggle('active', isActive);
                t.setAttribute('aria-selected', String(isActive));
            });
            expPanels.forEach(p => {
                p.classList.toggle('active', p.dataset.expPanel === target);
            });
        });
    });

    /* ── Modal ── */
    const modal = document.getElementById('project-modal');
    const mTitle = document.getElementById('modal-title');
    const mDesc = document.getElementById('modal-description');
    const mLearn = document.getElementById('modal-learned');
    const mScope = document.getElementById('modal-scope');
    const mScopeBlock = document.getElementById('modal-scope-block');
    const mTech = document.getElementById('modal-tech');
    const mTechBlock = document.getElementById('modal-tech-block');
    const mClose = document.querySelector('.modal-close');

    if (modal) {
        document.querySelectorAll('.open-modal').forEach(btn => {
            btn.addEventListener('click', () => {
                mTitle.textContent = btn.dataset.title || '';
                mDesc.textContent = btn.dataset.description || '';
                mLearn.textContent = btn.dataset.learned || '';

                if (mScope && mScopeBlock) {
                    const scope = btn.dataset.scope || '';
                    mScope.textContent = scope;
                    mScopeBlock.style.display = scope ? 'block' : 'none';
                }
                if (mTech && mTechBlock) {
                    const tech = btn.dataset.tech || '';
                    mTech.textContent = tech;
                    mTechBlock.style.display = tech ? 'block' : 'none';
                }

                modal.style.display = 'block';
                document.body.style.overflow = 'hidden';
            });
        });
        mClose.addEventListener('click', closeModal);
        modal.addEventListener('click', e => { if (e.target === modal) closeModal(); });
        document.addEventListener('keydown', e => { if (e.key === 'Escape') closeModal(); });
    }
    function closeModal() {
        modal.style.display = 'none';
        document.body.style.overflow = '';
    }

    /* ── Smooth anchor scroll ── */
    document.querySelectorAll('a[href^="#"]').forEach(a => {
        a.addEventListener('click', function (e) {
            e.preventDefault();
            const t = document.querySelector(this.getAttribute('href'));
            if (t) t.scrollIntoView({ behavior: 'smooth', block: 'start' });
        });
    });

    /* ── Parallax hero portrait on mouse move ── */
    const heroPortrait = document.querySelector('.hero-portrait img');
    const hero = document.querySelector('.hero');
    if (heroPortrait && hero && window.innerWidth > 900) {
        hero.addEventListener('mousemove', e => {
            const rect = hero.getBoundingClientRect();
            const x = (e.clientX - rect.left) / rect.width - 0.5;
            const y = (e.clientY - rect.top) / rect.height - 0.5;
            heroPortrait.style.transform = `translate(${x * 12}px, ${y * 8}px) scale(1)`;
        });
        hero.addEventListener('mouseleave', () => {
            heroPortrait.style.transform = 'translate(0,0) scale(1)';
            heroPortrait.style.transition = 'transform 0.6s ease';
            setTimeout(() => { heroPortrait.style.transition = ''; }, 600);
        });
    }
});
