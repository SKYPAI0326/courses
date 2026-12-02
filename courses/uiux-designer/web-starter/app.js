// 示範資料：重新整理後回到這份預設資料。
// status：overdue 逾期、today 今天到期、progress 進行中；done 為 true 時一律顯示「已完成」。
const ME = '小晴';
const tasks = [
  {
    id: 'A-102', title: '整理交付包給客戶', summary: '匯出設計稿、規格說明與切圖',
    description: '把最新版設計稿、規格說明和切圖整理成一包，交給客戶確認。',
    status: 'overdue', lateLabel: '逾期 1 天', due: '週二 18:00', dueNote: '（已逾期 1 天）',
    people: ['小晴', '小安'], project: '官網改版',
    checklist: [['匯出設計稿 PNG', true], ['寫好規格說明', true], ['檢查切圖命名', false], ['寄給客戶確認', false]],
    files: [['登入畫面 v3.fig', '2.4 MB'], ['規格說明.pdf', '860 KB']], done: false
  },
  {
    id: 'A-097', title: '確認首頁格線與跨欄', summary: '手機四欄、桌面十二欄，主區跨 8 欄',
    description: '對照規則表的格線，確認手機四欄、桌面十二欄，主區跨 8 欄、側區跨 4 欄。',
    status: 'today', due: '今天 17:00', dueNote: '',
    people: ['小晴'], project: '官網改版',
    checklist: [['手機版對齊四欄', true], ['桌面版主區跨 8 欄', false], ['側區跨 4 欄', false]],
    files: [['首頁格線.fig', '1.8 MB']], done: false
  },
  {
    id: 'A-091', title: '登入畫面對比檢查', summary: '白字 × Primary 7.90 : 1，提示字 5.32 : 1',
    description: '逐一量登入畫面的文字對比，白字在主色上 7.90 : 1，提示字 5.32 : 1，都要過 AA。',
    status: 'progress', due: '週五 12:00', dueNote: '',
    people: ['小宇', '小晴'], project: '登入流程',
    checklist: [['按鈕字對比', true], ['提示字對比', false], ['錯誤訊息對比', false]],
    files: [], done: false
  },
  {
    id: 'A-088', title: '建立色卡與文字樣式', summary: '20 色、8 種文字樣式',
    description: '照規則表建立 20 個顏色變數和 8 種文字樣式，畫面上的顏色都綁變數。',
    status: 'progress', due: '週一 10:00', dueNote: '',
    people: ['小晴'], project: '設計系統',
    checklist: [['建立顏色變數', true], ['建立文字樣式', true]], files: [], done: true
  },
  {
    id: 'A-085', title: '登入畫面套上格線', summary: '手機四欄，左右邊界 24',
    description: '登入畫面改成手機四欄格線，左右邊界 24，輸入框和按鈕跨滿四欄。',
    status: 'progress', due: '上週五 17:00', dueNote: '',
    people: ['小晴'], project: '登入流程',
    checklist: [['設定四欄格線', true], ['對齊輸入框與按鈕', true]], files: [], done: true
  },
  {
    id: 'A-083', title: '按鈕做成元件', summary: '主要、次要兩種，八種狀態',
    description: '把主要與次要按鈕做成元件，一般、滑過、按下、停用各一種樣子。',
    status: 'progress', due: '上週四 15:00', dueNote: '',
    people: ['小安'], project: '設計系統',
    checklist: [['主要按鈕四種狀態', true], ['次要按鈕四種狀態', true]], files: [], done: true
  },
  {
    id: 'A-080', title: '清單卡加上陰影層次', summary: '卡片一層、浮動按鈕兩層',
    description: '照規則表的陰影層次：卡片一層、浮動按鈕與底部列兩層、對話框三層。',
    status: 'progress', due: '上週三 12:00', dueNote: '',
    people: ['小安', '小晴'], project: '設計系統',
    checklist: [['卡片套層次 1', true], ['浮動按鈕套層次 2', true]], files: [], done: true
  },
  {
    id: 'A-076', title: '整理規則表第一版', summary: '顏色、文字樣式與對比紀錄',
    description: '把顏色、文字樣式和對比檢查的結果整理成規則表第一版。',
    status: 'progress', due: '上週二 18:00', dueNote: '',
    people: ['小宇'], project: '設計系統',
    checklist: [['顏色區', true], ['文字樣式區', true], ['對比紀錄', true]], files: [], done: true
  }
];

const filters = [
  { key: 'all', label: '全部', test: () => true },
  { key: 'today', label: '今天', test: task => !task.done && task.status === 'today' },
  { key: 'overdue', label: '逾期', test: task => !task.done && task.status === 'overdue' },
  { key: 'done', label: '已完成', test: task => task.done }
];
const badgeInfo = {
  overdue: task => ['badge-error', task.lateLabel],
  today: () => ['badge-warning', '今天到期'],
  progress: () => ['badge-primary', '進行中'],
  done: () => ['badge-neutral', '已完成']
};

const $ = selector => document.querySelector(selector);
const dialog = $('#confirm-dialog');
let selectedTask = null;
let currentFilter = 'all';
let toastTimer;

function el(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined) node.textContent = text;
  return node;
}
function icon(name, size) {
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  svg.setAttribute('class', `icon icon-${size}`);
  svg.setAttribute('aria-hidden', 'true');
  const use = document.createElementNS('http://www.w3.org/2000/svg', 'use');
  use.setAttribute('href', '#i-' + name);
  svg.append(use);
  return svg;
}
function badge(task) {
  const [tone, label] = badgeInfo[task.done ? 'done' : task.status](task);
  return el('span', 'badge ' + tone, label);
}
function avatars(people) {
  const box = el('span', 'avatars');
  people.forEach(name => box.append(el('span', 'avatar avatar-32', name.slice(-1))));
  return box;
}

function showScreen(id) {
  ['login-screen', 'list-screen', 'detail-screen'].forEach(name => { $('#' + name).hidden = name !== id; });
  $('#bottom-nav').hidden = id !== 'list-screen';
  $('#fab').hidden = id !== 'list-screen';
  window.scrollTo(0, 0);
}

function renderSummary() {
  const done = tasks.filter(task => task.done).length;
  const pending = tasks.filter(task => !task.done);
  $('#done-count').textContent = done;
  $('#total-count').textContent = `/ ${tasks.length} 件已完成`;
  $('#week-progress').style.width = (done / tasks.length * 100) + '%';
  $('#stat-today').textContent = pending.filter(task => task.status === 'today').length;
  $('#stat-overdue').textContent = pending.filter(task => task.status === 'overdue').length;
  $('#stat-progress').textContent = pending.filter(task => task.status === 'progress').length;
}

function renderFilters() {
  const box = $('#filters');
  box.replaceChildren();
  filters.forEach(filter => {
    const chip = el('button', 'chip', `${filter.label} ${tasks.filter(filter.test).length}`);
    chip.type = 'button';
    chip.setAttribute('aria-pressed', String(filter.key === currentFilter));
    chip.addEventListener('click', () => { currentFilter = filter.key; renderList(); });
    box.append(chip);
  });
}

function renderList() {
  renderSummary();
  renderFilters();
  const list = $('#task-list');
  list.replaceChildren();
  const visible = tasks.filter(filters.find(filter => filter.key === currentFilter).test);
  $('#empty-message').hidden = visible.length !== 0;
  visible.forEach(task => {
    const card = el('button', 'task-card' + (task.done ? ' is-done' : ''));
    card.type = 'button';
    card.setAttribute('aria-label', `查看任務：${task.title}，${badgeInfo[task.done ? 'done' : task.status](task)[1]}，期限 ${task.due}`);

    const top = el('span', 'task-top');
    top.append(badge(task), el('span', 'type-caption muted', '#' + task.id));

    const text = el('span', 'task-text');
    text.append(el('span', 'task-title', task.title), el('span', 'task-desc', task.summary));

    const bottom = el('span', 'task-bottom');
    const due = el('span', 'due' + (!task.done && task.status === 'overdue' ? ' is-late' : ''));
    due.append(icon('clock', 16), document.createTextNode(task.due));
    bottom.append(avatars(task.people), due);
    if (task.done) {
      // 已完成的勾選圖案用交付包裡的透明 PNG 徽章
      const img = el('img', 'done-badge');
      img.src = 'assets/status-badge.png';
      img.alt = '';
      bottom.append(img);
    } else {
      bottom.append(el('span', 'check-box-static'));
    }

    card.append(top, text, bottom);
    card.addEventListener('click', () => openDetail(task));
    list.append(card);
  });
}

function openList() {
  renderList();
  showScreen('list-screen');
}

function renderChecklist(task) {
  const box = $('#checklist');
  box.replaceChildren();
  task.checklist.forEach((item, index) => {
    const row = el('label', 'check-item');
    const input = el('input', 'checkbox');
    input.type = 'checkbox';
    input.checked = item[1];
    input.disabled = task.done;
    input.addEventListener('change', () => { task.checklist[index][1] = input.checked; updateChecklistCount(task); });
    row.append(input, el('span', 'type-body', item[0]));
    box.append(row);
  });
  updateChecklistCount(task);
}
function checklistText(task) {
  return `${task.checklist.filter(item => item[1]).length} / ${task.checklist.length}`;
}
function updateChecklistCount(task) {
  const checked = task.checklist.filter(item => item[1]).length;
  $('#checklist-count').textContent = checklistText(task) + ' 完成';
  $('#checklist-progress').style.width = (checked / task.checklist.length * 100) + '%';
}

function openDetail(task) {
  selectedTask = task;
  $('#detail-badge').replaceChildren(badge(task));
  $('#detail-id').textContent = '#' + task.id;
  $('#detail-title').textContent = task.title;
  $('#detail-description').textContent = task.description;
  const due = $('#detail-due');
  due.textContent = task.due + (task.done ? '' : task.dueNote);
  due.classList.toggle('is-late-text', !task.done && task.status === 'overdue');
  $('#detail-avatars').replaceChildren(...avatars(task.people).childNodes);
  $('#detail-people').textContent = task.people.join('、');
  $('#detail-project').textContent = task.project;
  renderChecklist(task);
  $('#attachments').hidden = task.files.length === 0;
  $('#files').replaceChildren(...task.files.map(([name, size]) => {
    const file = el('div', 'file');
    const iconBox = el('span', 'file-icon');
    iconBox.append(icon('file', 20));
    const meta = el('span', 'file-meta');
    meta.append(el('span', 'type-label-small', name), el('span', 'type-caption muted', size));
    file.append(iconBox, meta);
    return file;
  }));
  const complete = $('#complete-task');
  complete.disabled = task.done;
  $('#complete-label').textContent = task.done ? '已完成' : '標記為完成';
  showScreen('detail-screen');
}

function others(task) {
  return task.people.filter(name => name !== ME);
}
function openConfirm() {
  if (!selectedTask || selectedTask.done) return;
  const notify = others(selectedTask);
  $('#dialog-text').textContent = (notify.length ? `完成後會通知${notify.join('、')}，` : '完成後') + '任務移到「已完成」，需要時可以再打開。';
  $('#dialog-task').textContent = selectedTask.title;
  $('#dialog-progress').textContent = checklistText(selectedTask);
  dialog.showModal();
}

function showToast(message, withIcon = true) {
  $('#feedback-text').textContent = message;
  $('#feedback .icon').style.display = withIcon ? '' : 'none';
  $('#feedback').hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { $('#feedback').hidden = true; }, 4000);
}

$('#login-form').addEventListener('submit', event => { event.preventDefault(); openList(); });
$('#toggle-password').addEventListener('click', event => {
  const field = $('#password');
  const show = field.type === 'password';
  field.type = show ? 'text' : 'password';
  event.currentTarget.setAttribute('aria-pressed', String(show));
  event.currentTarget.setAttribute('aria-label', show ? '隱藏密碼' : '顯示密碼');
});
$('#back-button').addEventListener('click', openList);
$('#complete-task').addEventListener('click', openConfirm);
$('#cancel-button').addEventListener('click', () => dialog.close());
$('#confirm-button').addEventListener('click', () => {
  if (!selectedTask || selectedTask.done) return;
  selectedTask.done = true;
  dialog.close();
  openList();
  const notify = others(selectedTask);
  showToast(notify.length ? `已標記完成，已通知${notify.join('、')}` : '已標記完成');
});
dialog.addEventListener('click', event => {
  const box = dialog.getBoundingClientRect();
  const outside = event.clientX < box.left || event.clientX > box.right || event.clientY < box.top || event.clientY > box.bottom;
  if (event.target === dialog && outside) dialog.close();
});
// 示範網站沒有做的功能：按了只顯示提示，不會壞掉。
document.querySelectorAll('[data-demo]').forEach(button => {
  button.addEventListener('click', () => showToast('示範網站沒有做這個功能', false));
});

showScreen('login-screen');
