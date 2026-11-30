const select = document.getElementById('role-focus');
const picker = select?.closest('.role-picker');
const workList = document.querySelector('.work-list');
const archiveGrid = document.querySelector('.archive-grid');
const careerList = document.querySelector('.career-list');
const toolGrid = document.querySelector('.tool-grid');

if (select && picker) {
  picker.hidden = false;

  const items = document.querySelectorAll('[data-roles]');

  function applyRole(role) {
    const filtering = Boolean(role && role !== 'general');

    workList?.toggleAttribute('data-role-filtered', filtering);
    archiveGrid?.toggleAttribute('data-role-filtered', filtering);
    careerList?.toggleAttribute('data-role-filtered', filtering);
    toolGrid?.toggleAttribute('data-role-filtered', filtering);

    items.forEach((el) => {
      const roles = (el.getAttribute('data-roles') || '').split(',').map((r) => r.trim());
      const match = filtering && (roles.includes(role) || roles.includes('all'));
      el.toggleAttribute('data-role-match', match);
      el.classList.toggle('role-match', match && (el.classList.contains('work-card') || el.classList.contains('archive-card')));
    });
  }

  const initialRole = new URLSearchParams(location.search).get('role');
  if (initialRole && Array.from(select.options).some((o) => o.value === initialRole)) {
    select.value = initialRole;
    applyRole(initialRole);
  }

  select.addEventListener('change', () => {
    const role = select.value;
    applyRole(role);
    const url = new URL(location.href);
    if (role === 'general') {
      url.searchParams.delete('role');
    } else {
      url.searchParams.set('role', role);
    }
    history.replaceState(null, '', url);
  });
}
