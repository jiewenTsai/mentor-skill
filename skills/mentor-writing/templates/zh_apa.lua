-- Chinese papers: APA punctuation for citations, Chinese references and object names. Format only, never wording.
-- Add to main.qmd: format: apaquarto-docx: filters: [{at: post-render, path: zh_apa.lua}]
local function cjk(s) return s:find("[\228-\233][\128-\191][\128-\191]") ~= nil end
local str = pandoc.utils.stringify
local CJK = "([\228-\233][\128-\191][\128-\191])"
-- For each work in the bracket, true when its commas are full-width: a Chinese
-- family name, or no name at all, as in 王小明[-@key, 頁 3].
-- 「（Jöreskog, 1969；王小明，2020）」: each work keeps its own kind.
local function chinese(c)
  local t = str(c.content)
  for _, k in ipairs(c.citations) do                     -- 「參見」 is not a name
    local a, b = t:find(str(k.prefix), 1, true)
    if a then t = t:sub(1, a - 1) .. t:sub(b + 1) end
  end
  local wide = {}
  for work in t:gsub("；", ";"):gmatch("[^;]+") do
    local name = work:gsub("^[%s(]+", ""):match("^[^,(]*")
    if name:find("^%d%d%d%d") then wide[#wide + 1] = #wide == 0 or wide[#wide]
    else
      for _, w in ipairs { "與", "及", "和", "等人", "等" } do name = name:gsub(w, "") end
      wide[#wide + 1] = cjk(name) or work:find("，", 1, true) ~= nil
    end
  end
  return wide
end
local function fix(s, wide)
  s = s:gsub("%(", "（"):gsub("%)", "）"):gsub(";%s*", "；"):gsub("^&$", "與"):gsub(CJK .. "%.", "%1")
  if wide then s = s:gsub(",%s*", "，") end
  if s == "等" or s == "等，" or s == "等," then s = s:gsub("等", "等人") end
  return s
end
-- drop a space that touches a full-width sign or sits between two CJK characters
local function squeeze(ils)
  local out = pandoc.List()
  local function edge(x, last)
    local t = str(x); if t == "" then return "" end
    return last and t:sub(-3) or t:sub(1, 3)
  end
  for i, x in ipairs(ils) do
    if x.t == "Space" and i > 1 and i < #ils then
      local a, b = edge(ils[i - 1], true), edge(ils[i + 1], false)
      local wide = { ["（"] = 1, ["）"] = 1, ["；"] = 1, ["，"] = 1, ["。"] = 1, ["、"] = 1, ["："] = 1 }
      if not (wide[a] or wide[b] or (cjk(a) and (cjk(b)))) then out:insert(x) end
    else out:insert(x) end
  end
  return out
end
local function cite(c)
  local wide, n = chinese(c), 1
  c.content = c.content:walk { Str = function(s)
    local now = wide[n]
    if s.text:gsub("；", ";"):find(";", 1, true) then n = n + 1 end
    s.text = fix(s.text, now)
    return s
  end }
  c.content = c.content:walk { Inlines = squeeze }
  return c
end
-- References. In 「Lord, F. M.」 \1 stands for the comma and \2 for the inner space until words() puts them back.
local INITIAL = "[%u\195-\197][\128-\191]?%."
local function words(s) return pandoc.Inlines((s:gsub("\1", ", "):gsub("\2", " "))) end
local function names(s)                                  -- 王小明., & 李大華. (编) -> 王小明、李大華（编）
  local list, role = s:match("^(.-)%s*(%b())%.?%s*$")
  s = (list or s):gsub("%s+$", ""):gsub(",?%s+&%s+", "、")
  if not s:find(INITIAL .. "%s+[%a\195-\197][%l\128-\191]") then     -- not 「F. M. Lord」, as editors print
    s = s:gsub(",%s+(" .. INITIAL .. ")", "\1%1")
  end
  s = s:gsub(",%s+", "、"):gsub(CJK .. "%.", "%1"):gsub("%.%s+", ".\2")
  if not s:find("[%s%-.\1\2]" .. INITIAL .. "$") then s = s:gsub("%.$", "") end
  return s .. (role and "（" .. role:sub(2, -2) .. "）" or "")
end
local function punct(s, nested)
  if nested and not cjk(s) then return s end             -- a Latin title in italics
  s = s:gsub("(%s收入%s+)([^()]+%b())", function(a, b) return a .. names(b) end)
  s = s:gsub("？%.%s*", "？"):gsub("！%.%s*", "！")      -- a title that ends with ？ takes no 。
  s = s:gsub(",%s+", "，"):gsub(",$", "，"):gsub("%f[%a]([NV]ol?s?%.)%s+(%d)", "%1\2%2")
  s = s:gsub("(%.?)%s+(%b())", function(dot, b)          -- in brackets a dot is an abbreviation: (No. 12)
    return (nested and dot or dot:gsub("%.", "。")) .. "（" .. b:sub(2, -2):gsub("%.%s+", ".\2") .. "）"
  end)
  return nested and s or (s:gsub("%.%s+", "。"):gsub("%.$", "。"))
end
local function body(ils, nested)
  local out, run = pandoc.List(), ""
  local function flush()
    local last = out[#out] and str(out[#out]):sub(-3)
    if last == "？" or last == "！" then run = run:gsub("^%.%s*", "") end
    local text, url = run:match("^(.-)(https?://.*)$")
    out:extend(words(punct(text or run, nested) .. (url or "")))
    run = ""
  end
  for _, x in ipairs(ils) do
    if x.t == "Str" or x.t == "Space" or x.t == "SoftBreak" then run = run .. str(x)
    else
      flush()
      if x.t ~= "Link" and x.content then x.content = squeeze(body(x.content, true)) end
      out:insert(x)
    end
  end
  flush()
  return out
end
local function entry(p)
  local ils, from, to = p.content, nil, nil
  local function open(i) return ils[i] and ils[i].t == "Str" and ils[i].text:sub(1, 1) == "(" end
  for i = 3, #ils do                                     -- the date: (2020a) (2019, 五月) (in press)
    if open(i) and (ils[i].text:find("^%(%d%d%d%d") or str(ils[i - 2]):sub(-1) == ".") then from = i; break end
  end
  while from do
    to = from
    while ils[to] and not str(ils[to]):find(")", 1, true) do to = to + 1 end
    if not ils[to] then return nil end
    if ils[from].text:find("^%(%d%d%d%d") or not open(to + 2) then break end
    from = to + 2                                        -- that was (编), the date is next
  end
  if not from then return nil end
  local function part(a, b) return pandoc.Inlines({ table.unpack(ils, a, b) }) end
  local who = part(1, from - 1)
  if not cjk(str(who)) then return nil end               -- a Latin author keeps plain APA
  local out
  if who:find_if(function(x) return x.t ~= "Str" and x.t ~= "Space" and x.t ~= "Span" end) then  -- no author: the title stands first
    out = body(who)
    if out[#out].t == "Str" then out[#out].text = out[#out].text:gsub("。$", "") end
  else
    out = words(names(str(who)))
  end
  local date = str(part(from, to)):gsub("^%(", ""):gsub("%)%.?$", ""):gsub(",%s*", "，")
  out:extend(pandoc.Inlines("（" .. date .. "）。"))
  out:extend(body(part(to + 1, #ils)))
  p.content = squeeze(out)
  return p
end
local function ref(d)
  if (d.identifier or ""):find("^ref%-") then return d:walk { Para = entry, Plain = entry } end
end
return { { Cite = cite }, { Inlines = function(ils)
  local out = pandoc.List()
  for i, x in ipairs(ils) do
    local nxt, prv = ils[i + 1], ils[i - 1]
    local function obj(y) local s = y and y.t == "Link" and str(y) or ""
      return s:find("^表") or s:find("^圖") or s:find("^公式") or s:find("^附錄") end
    if x.t == "Space" and ((obj(nxt) and prv and cjk(str(prv):sub(-3))) or (prv and prv.t == "Link" and str(prv) == "附錄")) then goto continue end
    if not (x.t == "Space" and ((nxt and nxt.t == "Cite" and str(nxt):sub(1, 3) == "（") or (prv and prv.t == "Cite" and str(prv):sub(-3) == "）"))) then out:insert(x) end
    ::continue::
  end
  return out
end }, { Para = function(p)
  if str(p):gsub("：", ":"):find("^關鍵詞%s*:") then
    return p:walk { Str = function(x) x.text = x.text:gsub(",%s*", "、"):gsub(":", "："); return x end, Inlines = squeeze }
  end
end }, { Div = ref } }
