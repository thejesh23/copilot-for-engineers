# A 2 kg parcel is quoted at the 5 kg price

**What I did**

A customer brought a parcel that weighs exactly 2 kg, going across town.

```
python -m waybill quote --weight 2000 --to 110001
```

**What I expected**

The price list on the wall says "up to 2 kg: 7.00" for zone A.

**What happened**

```
Zone A, billed at 2 kg
  Base               11.00
  Fuel surcharge      1.38
  Total              12.38
```

11.00 is the "up to 5 kg" price. A parcel of 1999 g gets 7.00. The customer
noticed, and so did the three behind her.

It may not be only 2 kg. I have not tried the other weights on the list.
