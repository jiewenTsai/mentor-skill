-- Chinese papers: APA punctuation for citations, Chinese references and object names. Format only, never wording.
-- Add to main.qmd: format: apaquarto-docx: filters: [{at: post-render, path: zh_apa.lua}]
local function cjk(s) return s:find("[\228-\233][\128-\191][\128-\191]") ~= nil end
local str = pandoc.utils.stringify
local function fix(s)
  local latin = s:match("^[%(]?[A-Za-z%-]+,$")          -- （Lord, 1960） keeps its comma
  if latin then return (s:gsub("%(", "（")) end
  s = s:gsub("%(", "（"):gsub("%)", "）"):gsub(";%s*", "；"):gsub(",%s*", "，"):gsub("&", "與")
  if s == "等" or s == "等，" then s = s:gsub("等", "等人") end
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
      local wide = { ["（"] = 1, ["）"] = 1, ["；"] = 1, ["，"] = 1, ["。"] = 1, ["、"] = 1 }
      if not (wide[a] or wide[b] or (cjk(a) and (cjk(b)))) then out:insert(x) end
    else out:insert(x) end
  end
  return out
end
local function cite(c)
  c.content = c.content:walk { Str = function(s) s.text = fix(s.text); return s end, Inlines = squeeze }
  return c
end
local function ref(d)
  if not (d.identifier or ""):find("^ref%-") or not cjk(str(d)) then return nil end
  return d:walk { Inlines = function(ils)
    if not str(ils):find("%(%d%d%d%d%)") then
      return ils:walk { Str = function(s) s.text = s.text:gsub(",$", "，"); return s end }
    end
    local out, before = pandoc.List(), true
    for i, x in ipairs(ils) do
      if x.t == "Str" and x.text:find("^http") then before = nil end
      if x.t == "Link" then before = nil end
      if x.t == "Str" and before ~= nil then
        local s = x.text
        if s:find("^%(%d%d%d%d%)") then
          if #out > 0 and out[#out].t == "Str" then out[#out].text = out[#out].text:gsub("、$", "") end
          s = s:gsub("%((%d+)%)%.?", "（%1）。"); before = false
        elseif before then
          if s == "&" then s = "" else s = s:gsub("[,.]$", "") .. "、" end
        else
          s = s:gsub(",$", "，"):gsub("%.$", "。")
        end
        if s ~= "" then out:insert(pandoc.Str(s)) end
      elseif x.t == "Space" then
        if before == nil then out:insert(x) end
      else out:insert(x) end
    end
    return out
  end }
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
  if str(p):find("^關鍵詞") then return p:walk { Inlines = function(ils)
    local o = pandoc.List()
    for _, x in ipairs(ils) do
      if x.t == "Str" then x.text = x.text:gsub(",%s*", "、"):gsub(":", "："); o:insert(x)
      elseif x.t ~= "Space" then o:insert(x) end
    end
    return o
  end } end
end }, { Div = ref } }
