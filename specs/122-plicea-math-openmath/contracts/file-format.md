# Contract: the `.omt` sheet

```xml
<?xml version="1.0" encoding="UTF-8"?>
<OMOBJ xmlns="http://www.openmath.org/OpenMath" version="2.0">
  <OMATTR>
    <OMATP>
      <OMS cd="plicea_sheet1" name="frames"/>
      <OMA><OMS cd="list1" name="list"/>
        <OMA><OMS cd="plicea_sheet1" name="frame"/><OMSTR>f1</OMSTR><OMF dec="0"/><OMF dec="0"/><OMF dec="600"/><OMF dec="400"/><OMSTR>Product rule</OMSTR></OMA>
      </OMA>
    </OMATP>
    <OMA>
      <OMS cd="list1" name="list"/>
      <OMATTR id="c1">
        <OMATP>
          <OMS cd="plicea_sheet1" name="place"/><OMA><OMS cd="list1" name="list"/><OMF dec="40"/><OMF dec="60"/></OMA>
          <OMS cd="plicea_sheet1" name="frame"/><OMSTR>f1</OMSTR>
        </OMATP>
        <OMA>
          <OMS cd="list1" name="list"/>
          <OMATTR id="s1"><OMATP><OMS cd="plicea_sheet1" name="step"/><OMSTR/></OMATP>
            <OMA><OMS cd="calculus1" name="diff"/> ... </OMA>
          </OMATTR>
          <OMATTR id="s2">
            <OMATP>
              <OMS cd="plicea_sheet1" name="relation"/><OMS cd="relation1" name="eq"/>
              <OMS cd="plicea_sheet1" name="why"/><OMSTR>product rule</OMSTR>
            </OMATP>
            <OMA> ... </OMA>
          </OMATTR>
        </OMA>
      </OMATTR>
    </OMA>
  </OMATTR>
</OMOBJ>
```

Symbols of `plicea_sheet1` (attribution role): `frames`, `frame`, `place`, `step`, `relation`, `why`, `label`, `numbered`, `definition`, `from`. A file without them is read as one card per object.
