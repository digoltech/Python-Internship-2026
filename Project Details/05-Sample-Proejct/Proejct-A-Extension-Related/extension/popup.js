const API_BASE = "http://127.0.0.1:5050/api";

const saveButton = document.querySelector("#save-current");
const searchForm = document.querySelector("#search-form");
const searchInput = document.querySelector("#search-query");
const exportButton = document.querySelector("#export");
const bookmarkList = document.querySelector("#bookmark-list");
const statusMessage = document.querySelector("#status");

function setStatus(message, isError = false) {
  statusMessage.textContent = message;
  statusMessage.dataset.error = String(isError);
}

async function apiRequest(path, options = {}) {
  let response;
  try {
    response = await fetch(`${API_BASE}${path}`, options);
  } catch {
    throw new Error("Cannot reach the Python service. Start it with `python app.py`.");
  }

  if (response.status === 204) {
    return null;
  }

  const result = await response.json();
  if (!response.ok) {
    throw new Error(result.error || `Request failed with status ${response.status}.`);
  }
  return result;
}

function getActiveTab() {
  return new Promise((resolve, reject) => {
    chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
      const error = chrome.runtime.lastError;
      if (error) {
        reject(new Error(error.message));
        return;
      }
      resolve(tabs[0]);
    });
  });
}

function validWebAddress(rawUrl) {
  try {
    const url = new URL(rawUrl);
    return url.protocol === "http:" || url.protocol === "https:";
  } catch {
    return false;
  }
}

function makeButton(label, action, bookmarkId) {
  const button = document.createElement("button");
  button.type = "button";
  button.textContent = label;
  button.addEventListener("click", () => action(bookmarkId));
  return button;
}

function renderBookmarks(bookmarks) {
  bookmarkList.replaceChildren();

  if (bookmarks.length === 0) {
    const empty = document.createElement("li");
    empty.className = "empty-state";
    empty.textContent = "No saved pages match this view.";
    bookmarkList.append(empty);
    return;
  }

  for (const bookmark of bookmarks) {
    const item = document.createElement("li");
    item.className = "bookmark";

    if (validWebAddress(bookmark.url)) {
      const title = document.createElement("a");
      title.className = "bookmark-title";
      title.href = bookmark.url;
      title.target = "_blank";
      title.rel = "noopener noreferrer";
      title.textContent = bookmark.title || bookmark.url;
      item.append(title);
    } else {
      const title = document.createElement("span");
      title.className = "bookmark-title";
      title.textContent = bookmark.title || "Invalid saved address";
      item.append(title);
    }

    const address = document.createElement("p");
    address.className = "bookmark-url";
    address.textContent = bookmark.url;
    item.append(address);

    const savedDate = document.createElement("p");
    savedDate.className = "bookmark-date";
    savedDate.textContent = `Saved: ${bookmark.created_at}`;
    item.append(savedDate);

    const actions = document.createElement("div");
    actions.className = "bookmark-actions";
    actions.append(
      makeButton("Remove", removeBookmark, bookmark.id)
    );
    item.append(actions);
    bookmarkList.append(item);
  }
}

async function loadBookmarks(query = "") {
  const suffix = query ? `?q=${encodeURIComponent(query)}` : "";
  const result = await apiRequest(`/bookmarks${suffix}`);
  renderBookmarks(result.bookmarks);
}

async function removeBookmark(bookmarkId) {
  try {
    await apiRequest(`/bookmarks/${bookmarkId}`, { method: "DELETE" });
    setStatus("Bookmark removed.");
    await loadBookmarks(searchInput.value.trim());
  } catch (error) {
    setStatus(error.message, true);
  }
}

saveButton.addEventListener("click", async () => {
  saveButton.disabled = true;
  try {
    const tab = await getActiveTab();
    if (!tab?.url || !validWebAddress(tab.url)) {
      throw new Error("Open a regular HTTP or HTTPS webpage before saving.");
    }

    const result = await apiRequest("/bookmarks", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        title: tab.title || tab.url,
        url: tab.url,
      }),
    });
    setStatus(result.created ? "Page saved." : "Saved page title updated.");
    searchInput.value = "";
    await loadBookmarks();
  } catch (error) {
    setStatus(error.message, true);
  } finally {
    saveButton.disabled = false;
  }
});

searchForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  try {
    await loadBookmarks(searchInput.value.trim());
    setStatus("Search complete.");
  } catch (error) {
    setStatus(error.message, true);
  }
});

exportButton.addEventListener("click", async () => {
  try {
    const result = await apiRequest("/export");
    const file = new Blob([JSON.stringify(result, null, 2)], {
      type: "application/json",
    });
    const downloadUrl = URL.createObjectURL(file);
    const link = document.createElement("a");
    link.href = downloadUrl;
    link.download = "pagepocket-bookmarks.json";
    link.click();
    window.setTimeout(() => URL.revokeObjectURL(downloadUrl), 1000);
    setStatus("JSON export downloaded.");
  } catch (error) {
    setStatus(error.message, true);
  }
});

apiRequest("/health")
  .then(() => loadBookmarks())
  .then(() => setStatus("Connected to the local Python service."))
  .catch((error) => setStatus(error.message, true));
