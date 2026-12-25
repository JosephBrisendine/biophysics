-- Pandoc filter: from the Markdown of a chapter to the LaTeX of the book.
local ch, part, frontier = nil, nil, 0
local MATHIN = {}

local function tex(inlines)
  return (pandoc.write(pandoc.Pandoc({pandoc.Plain(inlines)}), "latex"):gsub("%s+$", ""))
end
local function raw(s) return pandoc.RawInline("latex", s) end
local function block(s) return pandoc.RawBlock("latex", s) end
local function esc(u) return (u:gsub("%%", "\\%%"):gsub("#", "\\#")) end

local inline = {
  Link = function(l) return raw("\\src{" .. esc(l.target) .. "}{" .. tex(l.content) .. "}") end,
}
local inline2 = {
  Strong = function(s)
    local t = pandoc.utils.stringify(s)
    if t:match("%.$") or t:match("%?$") then
      if #t > 45 then return raw("\\statement{" .. tex(s.content) .. "}") end
      return raw("{\\bfseries\\boldmath " .. tex(s.content) .. "}")
    end
    return raw("\\term{" .. tex(s.content) .. "}")
  end,
}
local function fix(b) return b:walk(inline):walk(inline2) end

local function strip_title(inlines)       -- "**1. Title.** rest"  ->  1, Title., rest
  local s = inlines[1]
  if not (s and s.t == "Strong") then return end
  local rest = pandoc.List(inlines)
  rest:remove(1)
  while rest[1] and rest[1].t == "Space" do rest:remove(1) end
  return s.content, rest
end

local function width(cells)
  local m, tot = 0, 0
  for _, c in ipairs(cells) do
    local n = 0
    for w in (pandoc.utils.stringify(c.contents):gsub("\\eqref{[^}]*}", "(1.1)")):gmatch("[^\n]") do n = n + 1 end
    m = math.max(m, n); tot = tot + n
  end
  return m
end

local function tbl(t)
  local id, cap = "", ""
  if t.caption.long[1] then
    local c = t.caption.long[1].content
    cap = tex(pandoc.List(c))
    id = t.identifier or ""
    local s, k = cap:match("^(.-)%s*\\{\\#(tbl:[%w%-]+)\\}%s*$")
    if s then cap, id = s, k end
  end
  local n = #t.colspecs
  local head = t.head.rows[1].cells
  local rows = t.bodies[1].body
  local w, sum = {}, 0
  for j = 1, n do
    local cs = {head[j]}
    for _, r in ipairs(rows) do cs[#cs + 1] = r.cells[j] end
    w[j] = width(cs)
    sum = sum + w[j]
  end
  local function cell(c) return c.contents[1] and tex(fix(pandoc.Plain(c.contents[1].content)).content) or "" end
  local answers = id:match("^tbl:answers") ~= nil
  local wide = sum > 74
  local spec, env = {}, wide and "tabularx" or "tabular"
  if wide then
    local cap_w, tot = {}, 0
    for j = 1, n do cap_w[j] = math.max(14, math.min(w[j], 95)) ^ 0.72; tot = tot + cap_w[j] end
    if answers then
      spec[1] = "l"
      for j = 2, n do spec[j] = "@{\\hspace{1.4em}}L{1}" end
    else
      for j = 1, n do spec[j] = string.format("L{%.3f}", n * cap_w[j] / tot) end
    end
  else
    for j = 1, n do spec[j] = "l" end
  end
  answers = id:match("^tbl:answers") ~= nil
  local o = {}
  local function add(s) o[#o + 1] = s end
  add("\\begin{table}[H]")
  add("\\caption{" .. cap .. "}\\label{" .. id .. "}")
  if answers then add("\\begin{answers}\\renewcommand{\\arraystretch}{1.28}") else add("\\small\\renewcommand{\\arraystretch}{1.2}") end
  local sp = "@{}" .. table.concat(spec) .. "@{}"
  if not wide then sp = "@{}" .. table.concat(spec, "@{\\hspace{1.6em}}") .. "@{}" end
  add("\\begin{" .. env .. "}" .. (wide and "{\\linewidth}" or "") .. "{" .. sp .. "}")
  if not answers then add("\\toprule") end
  if not answers then
    local hs = {}
    for j = 1, n do hs[j] = "\\thead{" .. cell(head[j]) .. "}" end
    add(table.concat(hs, " & ") .. " \\\\ \\midrule")
  end
  for i, r in ipairs(rows) do
    local cs = {}
    for j = 1, n do cs[j] = cell(r.cells[j]) end
    if answers then cs[1] = "\\ask{" .. cs[1] .. "}" end
    add(table.concat(cs, " & ") .. (i < #rows and " \\\\" or (answers and "" or " \\\\ \\bottomrule")))
  end
  add("\\end{" .. env .. "}")
  if answers then add("\\end{answers}") end
  add("\\end{table}")
  return block(table.concat(o, "\n"))
end

function Pandoc(doc)
  local out = pandoc.List()
  for _, b in ipairs(doc.blocks) do
    if b.t == "Header" and b.level == 1 then
      ch = b.identifier:match("ch:(%w+)")
      out:insert(block("\\chapter{" .. tex(b.content) .. "}\\label{" .. b.identifier .. "}"))
    elseif b.t == "Header" and b.classes:includes("unnumbered") then
      part = pandoc.utils.stringify(b)
      out:insert(block("\\closing{" .. part .. "}"))
    elseif b.t == "Header" then
      out:insert(block("\\section{" .. tex(b.content) .. "}\\label{" .. b.identifier .. "}"))
    elseif b.t == "OrderedList" and part == "Problems" then
      for i, item in ipairs(b.content) do
        local title, rest = strip_title(item[1].content)
        rest:insert(1, raw("\\problem{" .. ch .. ":" .. i .. "}{" .. tex(title) .. "}"))
        item[1] = pandoc.Para(rest)
        for _, x in ipairs(item) do out:insert(fix(x)) end
      end
    elseif b.t == "OrderedList" and ch == "oq" then
      for i, item in ipairs(b.content) do
        out:insert(block("\\question{" .. (b.start + i - 1) .. "}{" .. tex(fix(pandoc.Plain(item[1].content)).content) .. "}"))
        for j = 2, #item do out:insert(fix(item[j])) end
      end
    elseif b.t == "Para" and part == "Solutions" and b.content[1].t == "Strong" and pandoc.utils.stringify(b.content[1]):match("^%d+%. ") then
      local title, rest = strip_title(b.content)
      local n = pandoc.utils.stringify(title):match("^(%d+)")
      local t = tex(title):gsub("^%d+%.%s*", "")
      out:insert(fix(pandoc.Para({raw("\\solution{" .. ch .. ":" .. n .. "}{" .. t .. "}"), table.unpack(rest)})))
    elseif b.t == "Table" then
      out:insert(tbl(b))
    elseif b.t == "Figure" then
      local img
      b:walk({Image = function(i) img = i end})
      out:insert(block("\\begin{figure}[htbp]\n\\centering\\includegraphics{" .. img.src:match("([%w%-]+)%.pdf") .. "}\n\\caption{" .. tex(b.caption.long[1].content) .. "}\\label{" .. (b.identifier ~= "" and b.identifier or img.identifier) .. "}\n\\end{figure}"))
    else
      out:insert(fix(b))
    end
  end
  return pandoc.Pandoc(out, doc.meta)
end
