(() => {
  const nav = document.querySelector(".page-toc");
  const list = nav?.querySelector("ol");
  const headings = document.querySelectorAll(".lesson h2[id]");
  if (!nav || !list || headings.length === 0) return;

  for (const heading of headings) {
    const item = document.createElement("li");
    const link = document.createElement("a");
    link.href = `#${heading.id}`;
    link.textContent = heading.textContent;
    item.append(link);
    list.append(item);
  }
  nav.hidden = false;
})();
