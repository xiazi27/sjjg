// 创建地图
const map = L.map('map').setView([30, 120], 12);

// 添加底图
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png')
  .addTo(map);

// 加一个点
L.marker([30, 120])
  .addTo(map)
  .bindPopup('Hello Leaflet')
  .openPopup();
