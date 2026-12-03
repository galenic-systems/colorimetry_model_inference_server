function colorimetryForm() {
  return {
    r: '',
    g: '',
    b: '',
    touched: {},
    formError: '',
    validChannel(channel) {
      const raw = String(this[channel]).trim();
      if (!/^[+-]?\d+(?:\.\d{1,2})?$/.test(raw)) return false;
      const value = Number(raw);
      return Number.isFinite(value) && value >= 0 && value <= 255;
    },
    validAll() {
      return ['r', 'g', 'b'].every((channel) => this.validChannel(channel));
    },
    wasTouched(channel) {
      return Boolean(this.touched[channel]);
    },
    touchAll() {
      ['r', 'g', 'b'].forEach((channel) => { this.touched[channel] = true; });
    },
    formatChannel(channel) {
      this.touched[channel] = true;
      if (this.validChannel(channel)) this[channel] = Number(this[channel]).toFixed(2);
    },
    channelWidth(channel) {
      const value = Number(this[channel]);
      return `width: ${Number.isFinite(value) ? Math.min(100, Math.max(0, value / 255 * 100)) : 0}%`;
    },
    swatchStyle() {
      const value = (channel) => {
        const number = Number(this[channel]);
        return Number.isFinite(number) ? Math.min(255, Math.max(0, number)) : 0;
      };
      return `background-color: rgb(${value('r')}, ${value('g')}, ${value('b')})`;
    },
    hex() {
      const value = (channel) => {
        const number = Number(this[channel]);
        return Number.isFinite(number) ? Math.min(255, Math.max(0, Math.round(number))) : 0;
      };
      return `#${['r', 'g', 'b'].map((channel) => value(channel).toString(16).padStart(2, '0')).join('')}`.toUpperCase();
    },
  };
}

document.addEventListener('htmx:beforeRequest', (event) => {
  const form = event.target.closest?.('form[data-predict-form]');
  if (!form) return;
  const fields = ['r', 'g', 'b'].map((name) => form.elements.namedItem(name));
  const valid = fields.every((field) => {
    const raw = field.value.trim();
    return /^[+-]?\d+(?:\.\d{1,2})?$/.test(raw)
      && Number.isFinite(Number(raw))
      && Number(raw) >= 0
      && Number(raw) <= 255;
  });
  if (!valid) {
    event.preventDefault();
    form.dispatchEvent(new CustomEvent('client-invalid', { bubbles: true }));
  }
});

