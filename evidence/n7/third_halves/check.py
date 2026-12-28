"""Screen all 720 third positions per profile, then compare the leaders exactly."""
from fractions import Fraction as Q
from n7.core.exact import joint, scores


def test():
    if not __debug__:
        raise RuntimeError('enable assertions')
    count = 0
    for C in (Q(3, 2), Q(3, 2)+Q(1, 10**8), Q(25, 16), Q(13, 8)):
        for p in (Q(1, 10**6), Q(1, 2), Q(999999, 1000000)/C):
            for row in ((1, 2, 3, 4, 7000), (1, 100, 500, 6000, 7001),
                        (1, 2, 6999, 7000, 7999), (7995, 7996, 7997, 7998, 7999)):
                a = tuple(p*r/8000 for r in row) + (p, p*C)
                values = dict(scores(a, bits=110))
                block = [o for o in values if o[2] == '6']
                assert len(block) == 720 and len(values) == 5040
                for o in block:
                    head = ''.join(sorted(o[:2]+max(o[3:])))
                    tail = ''.join(i for i in '543210' if i not in head)
                    assert values[o]+35 <= max(values[head+'6'+tail],
                                              values['3456210'], values['2456310']), (a, o)
                best = max(values, key=values.get)
                rival = max(block, key=values.get)
                assert best[3] == '6' and joint(a, best) > joint(a, rival)
                count += len(block)
    print(f'[PASS] third position, {count} strict comparisons and {count//720} exact leader checks')


if __name__ == '__main__':
    test()
