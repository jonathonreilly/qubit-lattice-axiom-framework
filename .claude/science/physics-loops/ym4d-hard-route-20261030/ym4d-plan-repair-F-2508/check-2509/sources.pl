use strict;
use warnings;
use Digest::SHA;
my $lane = ".claude/science/physics-loops/ym4d-hard-route-20261030";
sub lines {
    my ($f,$i,$j)=@_;
    open my $in, '<', $f or die "$f: $!";
    my @a=<$in>; close $in or die $!;
    die "$f too short" if $j > scalar @a;
    my $s=join '',@a[$i-1..$j-1];
    $s =~ s/\n+\z//;
    return $s;
}
my $p="$lane/library/next-plan-astra63.md";
my $w="$lane/library/plan-F-astra63-check.md";
my $r="$lane/committee-Y/BRIEF-2508.txt";
my $f="$lane/ym4d-plan-2498/F.txt";
for my $t (['check', 'BRIEF.txt',13,27,$p,178,192],
           ['repair',$r,1,11,$p,234,244],
           ['embedded F',$r,15,31,$f,1,17],
           ['original F',$f,1,17,$p,156,172],
           ['finding',$r,35,69,$w,246,280]) {
    my ($nm,$a,$i,$j,$b,$k,$l)=@$t;
    die "$nm differs" unless lines($a,$i,$j) eq lines($b,$k,$l);
    print "$nm matches (end newlines ignored)\n";
}
my $nov='_releases/OpenAI-YM-20261104/lean';
for my $file ('BRIEF.txt',$r,$f,$p,$w,
    (map {"$lane/library/$_.md"} qw(plan-repair-F-fable plan-F-astra63 next-plan-astra63-check gap-wpar-astra62 gap-middle-fable)),
    "$lane/ym4d-fresh-attack-astra63/build.md","$lane/FINISH.md",
    (sort glob("$lane/ym4d-plan-repair-F-2508/guide*")),
    '_astra-thread/research/mass-gap/ym4d-20261215/followup/force62.md',
    (map {"$nov/$_.lean"} qw(YangMills/WilsonLattice YangMills/WilsonProof/PublishedLattice YM/Source/Construction YM/Gauge/Colors YM/RG/History YM/Lattice/Scale)),
    (map {"ym4d-check-2509/$_"} qw(Check2509.lean Limits2509.lean lean-toolchain lean1.log lean2.log lean3.log))) {
    my $sha=Digest::SHA->new(256);
    $sha->addfile($file,'b');
    print $sha->hexdigest, "  ", $file, "\n";
}
