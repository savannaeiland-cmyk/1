const bodyEl = document.getElementById('tableBody');
const updateEl = document.getElementById('updatedAt');
const statusEl = document.getElementById('status');

function formatMoney(value) {
  return `₭ ${value.toLocaleString('zh-CN')}`;
}

function render(items) {
  bodyEl.innerHTML = items.map((item) => {
    const symbol = item.direction === 'up' ? '▲' : item.direction === 'down' ? '▼' : '•';
    return `
      <tr>
        <td>${item.name}</td>
        <td>${formatMoney(item.price)}</td>
        <td class="${item.direction}">${symbol} ${item.change.toLocaleString('zh-CN')}</td>
        <td class="${item.direction}">${item.changePercent}%</td>
      </tr>
    `;
  }).join('');
}

async function refreshPrices() {
  try {
    const res = await fetch('/api/prices', { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    render(data.items);
    updateEl.textContent = data.updatedAt;
    statusEl.textContent = '实时更新中';
  } catch (err) {
    statusEl.textContent = '连接异常，重试中...';
    console.error(err);
  }
}

refreshPrices();
setInterval(refreshPrices, 2000);
