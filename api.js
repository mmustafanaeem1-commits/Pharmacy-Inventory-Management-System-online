// All communication with the backend goes through this file.
const store = sessionStorage;
async function api(path, body) {
  const headers = { "Content-Type": "application/json" };
  if (store.token) headers.Authorization = "Bearer " + store.token;
  const res = await fetch("/api/v1" + path, { method: body ? "POST" : "GET", headers, body: body && JSON.stringify(body) });
  const data = await res.json().catch(() => ({}));
  if (res.status === 401 && store.token) { store.clear(); location.reload(); }
  if (!res.ok) throw new Error(data.error || "The server could not complete the request.");
  return data;
}
