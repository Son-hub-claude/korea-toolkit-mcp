# packages: lxml
# task: parse and transform XML with XPath and XSLT
from lxml import etree

xml = b"""<?xml version="1.0"?>
<library>
  <book id="1" lang="en"><title>Dune</title><price>9.99</price></book>
  <book id="2" lang="fr"><title>Candide</title><price>5.50</price></book>
</library>"""

root = etree.fromstring(xml)
print(root.xpath("//book[price > 6]/title/text()"))
for book in root.iterfind("book"):
    print(book.get("id"), book.findtext("title"))

new = etree.SubElement(root, "book", id="3", lang="en")
etree.SubElement(new, "title").text = "Emma"
etree.SubElement(new, "price").text = "7.25"

xslt = etree.XSLT(etree.XML("""
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
  <xsl:template match="/library">
    <ul><xsl:for-each select="book"><xsl:sort select="title"/>
      <li><xsl:value-of select="title"/></li></xsl:for-each></ul>
  </xsl:template>
</xsl:stylesheet>"""))
print(str(xslt(root)))

xsd = etree.XMLSchema(etree.XML("""
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">
  <xs:element name="library"/>
</xs:schema>"""))
print("valid:", xsd.validate(root))
etree.ElementTree(root).write("library.xml", pretty_print=True, xml_declaration=True, encoding="UTF-8")
print(etree.tostring(root, pretty_print=True).decode())
