// Minimal FlowSpark plugin controller

figma.showUI(__html__, { width: 360, height: 320 });

// Helper: send status/error back to UI
function sendStatus(message) {
  figma.ui.postMessage({ type: 'flowspark:status', message });
}
function sendError(message) {
  figma.ui.postMessage({ type: 'flowspark:error', message });
}

figma.ui.onmessage = async (msg) => {
  try {
    if (!msg || typeof msg !== 'object') return;
    const { type } = msg;

    if (type === 'flowspark:generate') {
      const payload = msg.payload || {};
      sendStatus('Старт генерации...');

      // TODO: интеграция с backend API FlowSpark
      // Пример: const res = await fetch(`${BACKEND_URL}/api/generate/design-system`, { method: 'POST', body: JSON.stringify(payload) })
      // 
      // Пока — минимальная демонстрация: создадим фрейм и текстовый элемент
      const page = figma.currentPage;
      const frame = figma.createFrame();
      frame.name = 'FlowSpark Root';
      frame.resizeWithoutConstraints(720, 480);
      frame.x = 100;
      frame.y = 100;

      const text = figma.createText();
      await figma.loadFontAsync({ family: 'Inter', style: 'Regular' }).catch(() => undefined);
      text.characters = 'FlowSpark: генерация из JSON';
      text.y = 24;
      text.x = 24;

      frame.appendChild(text);
      page.appendChild(frame);

      sendStatus('Готово: создан базовый фрейм.');
      return;
    }

    if (type === 'flowspark:close') {
      figma.closePlugin();
      return;
    }
  } catch (e) {
    sendError(String(e && e.message ? e.message : e));
  }
};


