
// 画面Bを開いたときに実行
document.addEventListener('DOMContentLoaded', () => {
    loadDashboard();
});


// APIからデータを取得
async function loadDashboard() {
    try {
        const [summaryResponse, alertResponse] = await Promise.all([
            fetch('/api/dashboard-summary'),
            fetch('/api/alerts')
        ]);

        if (!summaryResponse.ok || !alertResponse.ok) {
            throw new Error('データの取得に失敗しました');
        }

        const groups = await summaryResponse.json();
        const alerts = await alertResponse.json();

        displayAlerts(alerts);
        displayGroups(groups);

    } catch (error) {
        console.error(error);

        document.getElementById('alert-list').textContent =
            'アラートを読み込めませんでした。';

        document.getElementById('group-cards').textContent =
            '一覧を読み込めませんでした。';
    }
}


// 期限間近アラートを表示
function displayAlerts(alerts) {
    const alertList = document.getElementById('alert-list');
    alertList.innerHTML = '';

    if (alerts.length === 0) {
        const message = document.createElement('p');
        message.textContent =
            '3日以内に期限を迎えるアイテムはありません。';
        alertList.appendChild(message);
        return;
    }

    alerts.forEach(item => {
        const card = document.createElement('div');
        card.className = 'alert-item';
        card.style.borderLeftColor = item.group_color;

        const name = document.createElement('strong');
        name.textContent = item.name;

        const detail = document.createElement('span');
        detail.textContent =
            `${item.group_name} / ${formatDate(item.expire_date)}（${getDaysText(item.days_left)}）`;

        card.appendChild(name);
        card.appendChild(detail);

        alertList.appendChild(card);
    });
}


// グループ別の直近3件を表示
function displayGroups(groups) {
    const groupCards = document.getElementById('group-cards');
    groupCards.innerHTML = '';

    if (groups.length === 0) {
        groupCards.textContent = 'グループがありません。';
        return;
    }

    groups.forEach(group => {
        const card = document.createElement('section');
        card.className = 'group-card';
        card.style.setProperty('--group-color', group.group_color);

        const title = document.createElement('h2');
        title.textContent = group.group_name;
        card.appendChild(title);

        if (group.items.length === 0) {
            const empty = document.createElement('p');
            empty.className = 'dashboard-empty';
            empty.textContent = '登録されているアイテムはありません。';
            card.appendChild(empty);
        }

        group.items.forEach(item => {
            const row = document.createElement('div');
            row.className = 'dashboard-item';

            if (item.days_left <= 3) {
                row.classList.add('days-urgent');
            } else if (item.days_left <= 7) {
                row.classList.add('days-soon');
            }

            const info = document.createElement('div');
            info.className = 'item-info';

            const name = document.createElement('span');
            name.textContent = item.name;
            info.appendChild(name);

            // 食材の消費期限・賞味期限を表示
            if (group.group_name === '食材' && item.kind) {
                const kind = document.createElement('span');
                kind.className = 'item-kind';

                if (item.kind === '消費期限') {
                    kind.classList.add('kind-shohi');
                } else if (item.kind === '賞味期限') {
                    kind.classList.add('kind-shomi');
                }

                kind.textContent = item.kind;
                info.appendChild(kind);
            }

            const date = document.createElement('span');
            date.className = 'item-date';
            date.textContent = formatDate(item.expire_date);

            row.appendChild(info);
            row.appendChild(date);
            card.appendChild(row);
        });

        groupCards.appendChild(card);
    });
}


// 日付を YYYY年M月D日 に変換
function formatDate(dateText) {
    const [year, month, day] = dateText.split('-');
    return `${year}年${Number(month)}月${Number(day)}日`;
}


// 期限までの日数を文章にする
function getDaysText(days) {
    if (days === 0) return '今日が期限';
    if (days === 1) return 'あと1日';
    return `あと${days}日`;
}
